# Maintaining the catalogue

[Home](README.md) · [Source data](papers.yml)

Edit papers.yml for all bibliographic updates. It uses UTF-8 and a shared BibTeX author, contact and ORCID. Topic order and paper order within each topic follow the YAML. Each paper has one primary topic. Use RESEARCH-MAP.md for editorial connections between topics.

1. Copy a paper entry and set a unique stable BibTeX key, full versioned Hexagon ID, year, title, topic slug, summary and AI disclosures. Use an optional note for the manuscript version. Copy the labels from the actual record and describe AI work without adding human contribution narratives.
2. For a revision, retain the citation key and replace the versioned ID. Review any links embedded in the AI text, the year, statement of results and version note.
3. Run the following commands from the repository root with Python 3.10 or newer.

```sh
python -m pip install -r requirements.txt
python build.py
python build.py --check
```

Review the diff and commit the YAML and regenerated files together. The generator writes README.md, PAPERS.md, AI-DISCLOSURE.md, references.bib, the topic pages and docs/index.html. Remove obsolete topic files manually if a slug changes. The check compares local output with the YAML and template. Verify external links and claims separately.

## Pages preview

Open docs/index.html locally. It is a standalone page with embedded styling. To publish later, select the main branch and /docs in GitHub Pages settings. No deployment is performed by the generator.

## Provenance

The initial records and summaries were adapted from [Etsuo Kato’s earlier catalogue](https://github.com/etsuokato/kneser-tetration/tree/795501f59556cb33b8a4fe07e961880cefef6d11) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The original repository retains the releases, detailed Diderot references and verification materials.
