"""Build the GitHub catalogue and a static GitHub Pages preview."""
import argparse
from collections import Counter
from html import escape, unescape
from pathlib import Path
import re
import subprocess
import sys
import unicodedata
from urllib.parse import unquote

import yaml

ROOT = Path(__file__).resolve().parent
ARCHIVE = "https://github.com/etsuokato/kneser-tetration"
REPO = "https://github.com/etsuokato/mathematics"
HEX = "https://hexagonmath.org/"

# Independent of the address supplied by the catalogue.
CONTACT = "etsuokato.r@gmail.com"
PUBLIC = set("""
AI-DISCLOSURE.md DEPENDENCIES.md MAINTENANCE.md PAPERS.md README.md RESEARCH-MAP.md
build.py test_build.py dependencies.yml docs/index.html papers.yml references.bib
requirements.txt template.html
""".split())
EMAIL = re.compile(r"[\w.+%'-]+@[\w.-]+\.\w+")
NOREPLY = re.compile(r"(?:[\w+-]+@users\.noreply\.github\.com|noreply@github\.com)")
# Consume only the software release itself. A later draft on the same line
# must still be checked, even when both labels wrap across lines.
SOFTWARE = r"(?:python-flint|python|sympy|flint|numpy|scipy|pandas|matplotlib|sagemath|mpmath)"
RELEASE = r"[\s:=-]+v?\d+(?:\.\d+)+\b"
VERSION_LABEL = re.compile(
    rf"(?P<software>\b{SOFTWARE}(?:\s+versions?)?{RELEASE})"
    rf"|\b(?:drafts?|manuscripts?|revisions?|versions?){RELEASE}"
    r"|\bdraft\s*#?\s*\d+\b|\bv0\.\d+\b", re.I)
BLOCK = {
    "local path": re.compile(r"(?:file:/{2}|/(?:mnt/data|home|users|workspace|tmp)/|\b[a-z]:[\\/])", re.I),
    "private reference": re.compile(
        r"(?:sandbox[:]|libfile[_]|(?:chatgpt\.com|chat\.openai\.com)/(?:g/[^/]+/)?(?:c|share|library)/?"
        r"|hexagon-dependencies-\d+|(?:internal|private)[ _-](?:id|status|notes?)\s*[:=])", re.I),
}
CAUTION = re.compile(
    r"\b(?:TODO|FIXME|unpublished|in preparation|pending|under review|draft no\.)\b"
    r"|[\u3040-\u30ff\u3400-\u9fff]|https?://(?!(?:github\.com|hexagonmath\.org|"
    r"orcid\.org|creativecommons\.org)(?:/|\s|$))", re.I)


def fail(label, reason):
    # Never echo the matching value, untrusted paths or YAML parser diagnostics.
    raise SystemExit(f"ERROR {label}: {reason}")


def inspect_text(label, text):
    decoded = unicodedata.normalize("NFKC", unescape(unquote(text)))
    for match in VERSION_LABEL.finditer(decoded):
        if not match.group("software"):
            number = len(decoded[:match.start() + 1].splitlines())
            fail(f"{label}:{number}", "draft label")
    for number, line in enumerate(decoded.splitlines(), 1):
        if any(address != CONTACT for address in EMAIL.findall(line)):
            fail(f"{label}:{number}", "unapproved email")
        for reason, pattern in BLOCK.items():
            if pattern.search(line):
                fail(f"{label}:{number}", reason)
        if label != "YAML value" and not label.endswith(".py") and CAUTION.search(line):
            print(f"WARNING {label}:{number}: review wording or URL", file=sys.stderr)


def fields(row, allowed, nested=()):
    if not isinstance(row, dict) or row.keys() - set(allowed.split()):
        raise ValueError
    for key, value in row.items():
        if key in nested:
            continue
        values = value if isinstance(value, list) else [value]
        for item in values:
            if not isinstance(item, (str, int)):
                raise ValueError
            if isinstance(item, str):
                inspect_text("YAML value", item)


class CatalogueLoader(yaml.SafeLoader):
    """Reject duplicate mapping keys before one value can hide another."""

    def construct_mapping(self, node, deep=False):
        mapping = super().construct_mapping(node, deep=deep)
        if len(mapping) != len(node.value):
            raise ValueError
        return mapping


def validate_yaml(path, text):
    try:
        data = yaml.load(text, Loader=CatalogueLoader)
        if path == "papers.yml":
            fields(data, "author orcid contact topics papers", ("topics", "papers"))
            if data["contact"] != CONTACT:
                fail(path, "unexpected contact")
            for topic in data["topics"].values():
                fields(topic, "name guide")
            for paper in data["papers"]:
                fields(paper, "key hexagon year topic title summary text_origin human_understanding ai author")
        else:
            fields(data, "schema_version as_of direction roles dependency_roles papers citations",
                   ("roles", "papers", "citations"))
            fields(data["roles"], "proof hypothesis rederived application context")
            for paper in data["papers"].values():
                fields(paper, "key hexagon title cited_by indirect_inputs")
            for citation in data["citations"]:
                fields(citation, "source target role reference cited_id pages passage bibliography note")
        return data
    except (yaml.YAMLError, ValueError, KeyError, AttributeError, TypeError):
        fail(path, "invalid YAML or unexpected fields")


def check_file(path, content):
    if path not in PUBLIC and not re.fullmatch(r"topics/[a-z][a-z0-9-]*\.md", path):
        fail("catalogue", "unexpected file (review the file list)")
    try:
        text = content.decode("utf-8")
    except UnicodeError:
        fail(path, "expected UTF-8 text")
    if "\0" in text:
        fail(path, "binary content")
    inspect_text(path, text)
    if path.endswith(".yml"):
        return validate_yaml(path, text)


def git(*args):
    try:
        return subprocess.check_output(["git", *args], cwd=ROOT, stderr=subprocess.DEVNULL)
    except (OSError, subprocess.CalledProcessError):
        fail("Git", "cannot read snapshot or identity")


def check_identity(value, role):
    match = re.search(rb"<([^<>]+)> \d+ [+-]\d{4}$", value.strip())
    if not match or not NOREPLY.fullmatch(match[1].decode("ascii", "replace")):
        fail(role, "expected GitHub noreply address")
    inspect_text(role, value[:match.start()].decode("utf-8", "replace"))


def check_commit(revision):
    if revision:
        oid = git("rev-parse", "--verify", "--end-of-options", revision + "^{commit}").strip().decode()
        headers, _, message = git("cat-file", "commit", oid).partition(b"\n\n")
        for role in ("author", "committer"):
            check_identity(next((h for h in headers.splitlines() if h.startswith(
                role.encode() + b" ")), b""), role)
        inspect_text("message", message.decode("utf-8", "replace"))
        entries = git("ls-tree", "-rz", oid)
    else:
        for role in ("AUTHOR", "COMMITTER"):
            check_identity(git("var", f"GIT_{role}_IDENT"), role)
        entries = git("ls-files", "--stage", "-z")
    # Read blobs directly so unstaged edits cannot mask the publication snapshot.
    snapshot = {}
    for record in entries.split(b"\0")[:-1]:
        meta, path = record.split(b"\t", 1)
        mode, second, third = meta.split()
        if mode not in (b"100644", b"100755") or (not revision and third != b"0"):
            fail("Git", "unexpected file type or unresolved merge")
        blob = (third if revision else second).decode()
        name = path.decode("utf-8", "replace")
        snapshot[name] = check_file(name, git("cat-file", "blob", blob))
    check_topics(snapshot)


def check_topics(snapshot):
    catalogue = snapshot.get("papers.yml")
    allowed = {f"topics/{slug}.md" for slug in catalogue["topics"]} if catalogue else set()
    if any(name.startswith("topics/") and name not in allowed for name in snapshot):
        fail("catalogue", "unexpected topic file")


def check_worktree():
    if (ROOT / ".git").exists():
        paths = [ROOT / p.decode("utf-8", "replace") for p in
                 git("ls-files", "-z", "--cached", "--others", "--exclude-standard").split(b"\0")[:-1]]
    else:
        paths = ROOT.rglob("*")
    snapshot = {}
    for file in paths:
        path = file.relative_to(ROOT).as_posix()
        if any(part.is_symlink() for part in (file, *file.parents) if ROOT in part.parents):
            fail("catalogue", "unexpected symbolic link")
        if file.is_dir() or re.fullmatch(r"__pycache__/[^/]+\.pyc", path):
            continue
        try:
            content = file.read_bytes()
        except OSError:
            fail("catalogue", "unreadable or missing file")
        snapshot[path] = check_file(path, content)
    check_topics(snapshot)
    if "papers.yml" not in snapshot:
        fail("catalogue", "missing papers.yml")
    return snapshot["papers.yml"]


parser = argparse.ArgumentParser()
mode = parser.add_mutually_exclusive_group()
mode.add_argument("--check", action="store_true", help="Check privacy and generated outputs")
mode.add_argument("--check-privacy", action="store_true", help="Inspect working files without building")
mode.add_argument("--check-commit", nargs="?", const="", metavar="REV",
                  help="Check the Git index and identities, or a specific commit and its message")
args = parser.parse_args()
if args.check_commit is not None:
    check_commit(args.check_commit)
    print("Git privacy check passed")
    sys.exit(0)

data = check_worktree()
if args.check_privacy:
    print("Working tree privacy check passed")
    sys.exit(0)
verify = args.check
papers, topics = data["papers"], data["topics"]
name = " ".join(reversed(data["author"].split(", ")))
orcid = "https://orcid.org/" + data["orcid"]
contact = data["contact"]


outputs = {}


def write(path, text):
    target = ROOT / path
    if target.is_symlink() or target.parent.is_symlink():
        fail("catalogue", "unexpected output link")
    result = (text.rstrip() + "\n").encode()
    check_file(path, result)
    if verify:
        if not target.exists() or target.read_bytes() != result:
            raise SystemExit(f"Regenerate {path}")
    else:
        outputs[target] = result


def bib(p):
    h = p["hexagon"]
    values = dict(author=p.get("author", data["author"]), title="{" + p["title"] + "}",
                  year=p["year"], howpublished="Hexagon preprint hexagon:" + h)
    values["url"] = HEX + h
    return "@misc{" + p["key"] + ",\n" + ",\n".join(
        f"  {key} = {{{value}}}" for key, value in values.items()) + "\n}"


def links(p):
    h = p["hexagon"]
    return f"[{h}]({HEX}{h}) · [PDF]({HEX}pdf/{h}) · BibTeX `{p['key']}`"


def topic_link(slug, prefix="topics/"):
    return f"[{topics[slug]['name']}]({prefix}{slug}.md)"


for slug in topics:
    if not re.fullmatch("[a-z][a-z0-9-]*", slug):
        fail("papers.yml", "invalid topic slug")
for field in ("key", "hexagon"):
    if len({p[field].split("v")[0] if field == "hexagon" else p[field] for p in papers}) != len(papers):
        raise ValueError(f"Duplicate {field}")
for p in papers:
    if not all(str(p[k]).strip() for k in ("title", "summary", "ai", "human_understanding", "text_origin")):
        fail("papers.yml", "invalid paper record")
    if (p["topic"] not in topics or not re.fullmatch(r"\d{4}\.\d{5}v[1-9]\d*", p["hexagon"])
            or not re.fullmatch("[A-Za-z0-9_-]+", p["key"]) or not isinstance(p["year"], int)):
        fail("papers.yml", "invalid paper record")

versions = Counter(int(p["hexagon"].split("v")[1]) for p in papers)
version_counts = " · ".join(f"v{v} ({versions[v]})" for v in sorted(versions))

home = [f"# Mathematics · {name}",
        f"[ORCID {data['orcid']}]({orcid}) · [{contact}](mailto:{contact})",
        f"**{len(papers)} preprints** in **{len(topics)} areas**. Each topic includes a reading guide and links to versioned Hexagon records and PDFs. For source files, open the record and select **Download source**.",
        "[All papers](PAPERS.md) · [BibTeX](references.bib) · [AI use](AI-DISCLOSURE.md) · [Research map](RESEARCH-MAP.md)",
        f"**Hexagon versions in this catalogue** · {version_counts}",
        "## Browse by topic", "| Topic | Papers |\n| --- | ---: |"]
index = ["# All preprints", "[Home](README.md) · [BibTeX](references.bib) · [AI disclosures](AI-DISCLOSURE.md)"]
ai = ["# AI use disclosures", "[Home](README.md) · [All papers](PAPERS.md)",
      "These summaries refer to the linked Hexagon versions. “Human understanding: no parts” means that no part of the mathematical contribution was reported as both checked and understood by a human at submission. See the individual records for full disclosures."]
nav, sections = [], []
for slug, topic in topics.items():
    group = [p for p in papers if p["topic"] == slug]
    home[-1] += f"\n| {topic_link(slug)} | {len(group)} |"
    page = ["# " + topic["name"], "[Home](../README.md) · [Research map](../RESEARCH-MAP.md) · [BibTeX](../references.bib)", topic["guide"]]
    index.append("## " + topic_link(slug))
    ai.append("## " + topic["name"])
    nav.append(f'<a href="#{slug}">{escape(topic["name"])} ({len(group)})</a>')
    sections.append(f'<section id="{slug}"><h2>{escape(topic["name"])}</h2><p>{escape(topic["guide"])}</p>')
    for p in group:
        title, h, key = p["title"], p["hexagon"], p["key"]
        page.extend(["## " + title, p["summary"], links(p) + f" · [AI use](../AI-DISCLOSURE.md#{key.lower()})"])
        index.append(f"**{title}**  \n" + links(p))
        ai.extend(["### " + key, f"[{title}]({HEX}{h})", f"**{p['text_origin']}** · **Human understanding: {p['human_understanding']}**", p["ai"]])
        sections.append(f'<article><h3><a href="{HEX}{h}">{escape(title)}</a></h3>'
                        f'<small>{h} · <a href="{HEX}pdf/{h}">PDF</a> · '
                        f'<a href="{REPO}/blob/main/AI-DISCLOSURE.md#{key.lower()}">AI use</a> · {key}</small></article>')
    sections.append('</section>')
    write(f"topics/{slug}.md", "\n\n".join(page))
home.extend(["## Sources and maintenance",
             f"The [original repository]({ARCHIVE}) preserves the first four manuscripts, their TeX sources, releases and the code for Figure 2. Cite the individual Hexagon version used.",
             "[Metadata](papers.yml) · [How to update the catalogue](MAINTENANCE.md)"])
write("README.md", "\n\n".join(home))
write("PAPERS.md", "\n\n".join(index))
write("AI-DISCLOSURE.md", "\n\n".join(ai))
write("references.bib", "\n\n".join(map(bib, papers)))
template = (ROOT / "template.html").read_text(encoding="utf-8")
write("docs/index.html", template.format(name=escape(name), orcid=orcid, repo=REPO,
      count=len(papers), navigation="\n".join(nav), sections="\n".join(sections)))
for target, result in outputs.items():
    target.parent.mkdir(exist_ok=True)
    target.write_bytes(result)
print(f"{len(papers)} papers across {len(topics)} topics")
