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


RESULTS = ("indirect_candidates", "confirmed_proof", "confirmed_hypothesis", "excluded")
DECISIONS = ("proof", "hypothesis", "stop")


def require(ok, reason):
    if not ok:
        fail("dependencies.yml", reason)


def check_list(items, expected):
    require(isinstance(items, list) and all(isinstance(x, str) for x in items)
            and len(items) == len(set(items)) and set(items) == set(expected),
            "inconsistent dependency list")


def check_dependencies(dep, catalogue):
    """Verify human decisions against every eligible path, including alternative routes."""
    require(dep["schema_version"] == 2, "expected schema 2 for the current catalogue")
    nodes = dep["papers"]
    current = {p["key"]: (p["hexagon"], p["title"]) for p in catalogue["papers"]}
    require(len(nodes) == len(current) == len(catalogue["papers"])
            and {p["key"]: (p["hexagon"], p["title"]) for p in nodes.values()} == current,
            "catalogue mismatch")
    require(all(re.fullmatch(r"[a-zA-Z0-9-]+", n) for n in nodes)
            and len({n.lower() for n in nodes}) == len(nodes), "ambiguous paper anchor")
    require(dep["reviewed_versions"] == {n: row["hexagon"] for n, row in nodes.items()},
            "release changed, review theorem uses")
    check_list(dep["dependency_roles"], {"proof", "hypothesis"})
    check_list(list(dep["roles"]), {"proof", "hypothesis", "rederived", "application", "context"})
    edges = {}
    graph = {n: [] for n in nodes}
    reverse = {n: [] for n in nodes}
    for c in dep["citations"]:
        u, v = c["source"], c["target"]
        require(u in nodes and v in nodes and u != v and (u, v) not in edges
                and c["role"] in dep["roles"], "invalid or duplicate citation")
        edges[u, v] = c["role"]
        reverse[v].append(u)
        if c["role"] in dep["dependency_roles"]:
            graph[u].append(v)
        base = HEX + "pdf/" + nodes[u]["hexagon"] + "#page="
        require(all(re.fullmatch(re.escape(base) + r"[1-9]\d*", c[k])
                    for k in ("passage", "bibliography")), "incorrect PDF source")
        identifier = nodes[v]["hexagon"].split("v")[0]
        require(re.fullmatch(re.escape(identifier) + r"(v[1-9]\d*)?", c["cited_id"]),
                "incorrect cited identifier")

    reviews = {}
    for row in dep["reviews"]:
        chain = tuple(row["chain"])
        require(len(chain) >= 2 and chain not in reviews and isinstance(row["reason"], str)
                and row["reason"].strip() and "\n" not in row["reason"] and "|" not in row["reason"],
                "duplicate or incomplete theorem review")
        require(all(isinstance(row[k], list) for k in DECISIONS), "invalid decision")
        reviews[chain] = row

    def routes(chain):
        for target in graph[chain[-1]]:
            require(target not in chain, "dependency cycle")
            path = chain + (target,)
            if len(path) >= 3 and target not in graph[path[0]]:
                yield path
            yield from routes(path)

    # A stop closes every extension of this prefix, never a different branch.
    required = {}
    total = 0
    for n, paper in nodes.items():
        check_list(paper["cited_by"], reverse[n])
        candidates, proof, conditions = set(), set(), set()
        for path in routes((n,)):
            total += 1
            target = path[-1]
            candidates.add(target)
            conditional = edges[path[:2]] == "hypothesis"
            for i in range(2, len(path)):
                prefix, step = path[:i], path[i]
                required.setdefault(prefix, set()).add(step)
                require(prefix in reviews, "missing theorem review")
                row = reviews[prefix]
                if step in row["stop"]:
                    break
                conditional |= step in row["hypothesis"] or edges[path[i-1:i+1]] == "hypothesis"
            else:
                (conditions if conditional else proof).add(target)
        for key, expected in zip(RESULTS, (candidates, proof, conditions - proof,
                                          candidates - proof - conditions)):
            check_list(paper[key], expected)
    require(reviews.keys() == required.keys(), "stale theorem review")
    for prefix, choices in required.items():
        check_list([n for k in DECISIONS for n in reviews[prefix][k]], choices)
    return total


def render_dependencies(dep, total):
    nodes, citations = dep["papers"], dep["citations"]
    counts = Counter(c["role"] for c in citations)
    pairs, proof, conditions, excluded = (
        sum(len(p[k]) for p in nodes.values()) for k in RESULTS)
    lines = [
        "# Citations and proof dependencies", "",
        "[Home](README.md) · [All papers](PAPERS.md) · [Research map](RESEARCH-MAP.md) · "
        "[Machine-readable data](dependencies.yml)", "",
        f"**{len(nodes)} papers · {len(citations)} citation pairs · {dep['as_of']}**", "",
        f"Across {total} paths, the paper graph gives **{pairs} indirect candidates**. "
        f"The theorem review found **{proof} proof inputs**, **{conditions} hypothesis-only "
        f"{'input' if conditions == 1 else 'inputs'}** "
        f"and **{excluded} exclusions**.", "",
        "## Reading the map", "",
        "Start with the citing paper. Each citation has one primary role, with proof use taking priority. "
        "Only proof and hypothesis links generate candidates. A candidate is reachable in at least two "
        "steps and is outside the direct inputs. Other citations may run in either direction.", "",
        "Follow the specific result used at each step. **Proof** carries the argument forward. "
        "**Hypothesis** limits the use to checking a condition. **Stop** closes that branch only. "
        "One proof path suffices even when a parallel proof exists. A condition counts separately "
        "only if no proof path survives. Exclusion requires every path to stop.", "",
        "The review follows the proofs as cited. For example, Abel-G11 §2 cites both Abel-G8 "
        "and Abel-G9 for the conjugacy. Abel-G9 Lemma 1.1 invokes Abel-G Lemma 4.2, "
        "so that route counts even though Abel-G8 also constructs the conjugacy.", "",
        "The review uses manuscript proofs and release records. "
        "It does not certify correctness or logical necessity. Only continuations relevant to "
        "indirect candidates appear in the branch tables. A paper can be a direct input on another route.", "",
        "For a new release, update the citation data and review each affected chain in "
        "[dependencies.yml](dependencies.yml). Record the versions examined and update the four "
        "indirect lists for each paper. Run `python build.py` to validate the decisions and rebuild "
        "this page. The checks enforce path coverage and consistency. The mathematical judgments "
        "come from the recorded reasons.", "",
        "| Role | Pairs | Meaning |", "|---|---:|---|",
    ]
    for role, meaning in dep["roles"].items():
        lines.append(f"| {role.title()} | {counts[role]} | {meaning} |")

    def link(n):
        return f"[{n}](#{n.lower()})"

    def links(items):
        return ", ".join(map(link, items)) or "—"

    lines.extend(["", "## Index", "",
                  "| Paper | Direct proof | Direct hypothesis | Candidates | Confirmed proof | Condition only | Citations |",
                  "|---|---|---|---:|---|---|---:|"])
    by_source = {n: [c for c in citations if c["source"] == n] for n in nodes}
    for n, p in nodes.items():
        rows = by_source[n]
        direct = [links(c["target"] for c in rows if c["role"] == k) for k in DECISIONS[:2]]
        lines.append(f"| {link(n)} | {direct[0]} | {direct[1]} | {len(p['indirect_candidates'])} | "
                     f"{links(p['confirmed_proof'])} | {links(p['confirmed_hypothesis'])} | {len(rows)} |")
    lines.extend(["", "## Evidence by paper", "",
                  "Reference labels link to the bibliography. Page links open a relevant passage within "
                  "the listed PDF pages. “Unversioned” means the citation omits the version. "
                  "Follow a paper name in a chain for its own references and passage links.", ""])
    for n, p in nodes.items():
        h = p["hexagon"]
        lines.extend([f"### {n}", "", f"**{p['title']}**  ", f"[{h}]({HEX}{h}) · `{p['key']}`",
                      "", "**Cited by** " + links(p["cited_by"]), ""])
        if p["indirect_candidates"]:
            for key, title in zip(RESULTS, ("Paper-level candidates", "Confirmed proof inputs",
                                            "Hypothesis only", "Excluded after review")):
                lines.append(f"- **{title}** {links(p[key])}")
            lines.extend(["", "| Chain so far | Proof | Hypothesis | Stop | Theorem evidence |",
                          "|---|---|---|---|---|"])
            for row in dep["reviews"]:
                if row["chain"][0] == n:
                    chain = " → ".join(map(link, row["chain"]))
                    decisions = " | ".join(links(row[k]) for k in DECISIONS)
                    lines.append(f"| {chain} | {decisions} | {row['reason']} |")
            lines.append("")
        else:
            lines.extend(["No indirect candidates.", ""])
        if by_source[n]:
            lines.extend(["| Ref. | Cited paper | Role | PDF pp. | Use |", "|---|---|---|---|---|"])
            for c in by_source[n]:
                v = re.search(r"v\d+$", c["cited_id"])
                lines.append(f"| {c['reference']}({c['bibliography']}) | {link(c['target'])} · "
                             f"{v[0] if v else 'Unversioned'} | {c['role'].title()} | "
                             f"[{c['pages']}]({c['passage']}) | {c['note']} |")
        else:
            lines.append("This paper cites no other paper in this collection.")
        lines.extend(["", "[Back to index](#index)", ""])
    return "\n".join(lines)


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
            # Older commits retain their original schema for privacy audits.
            legacy = data["schema_version"] == 1
            extra = () if legacy else ("reviews", "reviewed_versions")
            fields(data, "schema_version as_of direction roles dependency_roles papers citations "
                   + " ".join(extra), ("roles", "papers", "citations", *extra))
            fields(data["roles"], "proof hypothesis rederived application context")
            keys = "indirect_inputs" if legacy else " ".join(RESULTS)
            for paper in data["papers"].values():
                fields(paper, "key hexagon title cited_by " + keys)
            if not legacy:
                for n, version in data["reviewed_versions"].items():
                    if n not in data["papers"] or not isinstance(version, str):
                        raise ValueError
                    inspect_text("YAML value", version)
                for row in data["reviews"]:
                    fields(row, "chain proof hypothesis stop reason")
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
    if "dependencies.yml" not in snapshot:
        fail("catalogue", "missing dependencies.yml")
    return snapshot["papers.yml"], snapshot["dependencies.yml"]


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

data, dependencies = check_worktree()
try:
    path_count = check_dependencies(dependencies, data)
except (AttributeError, KeyError, TypeError, ValueError):
    fail("dependencies.yml", "invalid review or catalogue data")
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
write("DEPENDENCIES.md", render_dependencies(dependencies, path_count))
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
