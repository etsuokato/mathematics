"""Build the GitHub catalogue and a static GitHub Pages preview."""
import argparse
from collections import Counter
from html import escape
from pathlib import Path
import re
import yaml

ROOT = Path(__file__).resolve().parent
ARCHIVE = "https://github.com/etsuokato/kneser-tetration"
REPO = "https://github.com/etsuokato/mathematics"
HEX = "https://hexagonmath.org/"
data = yaml.safe_load((ROOT / "papers.yml").read_text(encoding="utf-8"))
papers, topics = data["papers"], data["topics"]
name = " ".join(reversed(data["author"].split(", ")))
orcid = "https://orcid.org/" + data["orcid"]
contact = data["contact"]
check = argparse.ArgumentParser()
check.add_argument("--check", action="store_true", help="Fail if outputs are stale")
verify = check.parse_args().check


def write(path, text):
    target = ROOT / path
    result = (text.rstrip() + "\n").encode()
    if verify:
        if not target.exists() or target.read_bytes() != result:
            raise SystemExit(f"Regenerate {path}")
    else:
        target.parent.mkdir(exist_ok=True)
        target.write_bytes(result)


def bib(p):
    h = p["hexagon"]
    values = dict(author=p.get("author", data["author"]), title="{" + p["title"] + "}",
                  year=p["year"], howpublished="Hexagon preprint hexagon:" + h)
    if p.get("note"):
        values["note"] = p["note"]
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
        raise ValueError(slug)
for field in ("key", "hexagon"):
    if len({p[field].split("v")[0] if field == "hexagon" else p[field] for p in papers}) != len(papers):
        raise ValueError(f"Duplicate {field}")
for p in papers:
    if not all(str(p[k]).strip() for k in ("title", "summary", "ai", "human_understanding", "text_origin")):
        raise ValueError(p["key"])
    if (p["topic"] not in topics or not re.fullmatch(r"\d{4}\.\d{5}v[1-9]\d*", p["hexagon"])
            or not re.fullmatch("[A-Za-z0-9_-]+", p["key"]) or not isinstance(p["year"], int)):
        raise ValueError(p["key"])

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
print(f"{len(papers)} papers across {len(topics)} topics")
