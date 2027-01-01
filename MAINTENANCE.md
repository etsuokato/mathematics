# Maintaining the catalogue

[Home](README.md) · [Catalogue data](papers.yml) · [Citation and dependency map](DEPENDENCIES.md)

Hexagon is the publication record. This repository helps readers find, compare and cite the published papers.

## Check the Hexagon release

For each new paper or revision, open the public record and PDF. Check the title, author, year, version, abstract, licence and AI disclosures. Expand all references and compare their number, order, bibliographic details and version labels with the PDF. Follow the links and compare any downloadable supplementary files with the submitted copies. For a batch of revisions, verify every release before updating the catalogue together.

## Update the catalogue

Edit [papers.yml](papers.yml) in UTF-8. It supplies the shared author, public research contact and ORCID. Its ordering determines the order of topics and papers. Use [RESEARCH-MAP.md](RESEARCH-MAP.md) for connections between topics.

1. Assign each new paper a unique, stable BibTeX key and one primary topic. Keep the key on revision. Record the latest public Hexagon ID including its version suffix, the publication year, title and a concise summary of the results and their scope.
2. Match the text-origin and human-understanding labels to the public record. Name the AI models, their versions and their actual tasks. Identify AI review and verification explicitly. Omit narratives about human contributions. Check the disclosure against the PDF and update any page links.
3. Keep internal manuscript numbers and draft labels out of all public files, including BibTeX notes and AI summaries. Retain public Hexagon versions, version-specific citations and AI model versions.

Run the following commands from the repository root with Python 3.10 or newer.

```sh
python -m pip install -r requirements.txt
python build.py
python build.py --check
```

The generator writes `README.md`, `PAPERS.md`, `AI-DISCLOSURE.md`, `references.bib`, the topic pages and `docs/index.html`. Remove obsolete topic files if a slug changes. The check compares these outputs with the YAML and template. Verify external links and claims separately.

## Update citations and proof dependencies

For every release, regenerate [dependencies.yml](dependencies.yml) and [DEPENDENCIES.md](DEPENDENCIES.md) separately from the catalogue build. Both files belong in the repository root.

1. Update the private citation records first. Record the version actually checked. Preserve the citing paper’s reference as printed, including whether it specifies a version. An unversioned citation stays unversioned even when the catalogue links to the latest release.
2. Classify each citation pair as proof, hypothesis, rederived, application or context. Only proof and hypothesis links enter the dependency graph. Recompute reverse citations and direct and indirect dependencies when links change.
3. Export only public fields for published papers, in English. Keep the private source outside the repository. Exclude work awaiting publication, revision plans, internal review lists and submission or verification status.
4. Match titles, Hexagon IDs, current versions and BibTeX keys to `papers.yml`. Check that both exports agree on roles, results used, reference labels and links to the relevant PDF passages and bibliography. Correct discrepancies in the source and regenerate both files.

## Check before and after publishing

Run these checks from a clean checkout with the Python environment outside the repository. The normal build checks working files and proposed outputs before writing generated files. The following checks do not regenerate anything.

```sh
python build.py --check-privacy
python build.py --check
python -B -m unittest -v test_build
```

- `--check-privacy` scans tracked working files and non-ignored additions. In a source copy without Git it scans the directory. Keep unrelated files outside the checkout.
- `--check` also compares generated outputs with the catalogue. Both checks cover the separate dependency files for privacy. Verify their bibliographic and mathematical content separately.
- Errors stop the check. Review warnings about wording or unfamiliar links before publishing. The checks flag unexpected paths and YAML fields, unapproved addresses, draft labels and common private references. Review any change to the public file list, schema or approved research address in `build.py` along with the tests.

Stage only intended files. Include the catalogue, generated pages, bibliography and both dependency files together when they change. Review the message, diff, public files and any PDF metadata manually. Use only the research address for public contact and GitHub noreply addresses for both Git identities.

1. Before committing, run `python build.py --check-commit`. This reads the Git index and proposed author and committer identities. Unstaged edits cannot hide a staged value.
2. After committing, run `python build.py --check-commit HEAD` before pushing. This checks the recorded identities, message and complete file snapshot. Check each outgoing commit by revision if there are several. A later deletion leaves earlier commits visible.
3. For API updates, check the proposed snapshot locally before uploading. Verify the resulting tree, message and both identities before updating the public branch. Repeat the checks after any change.

These commands run on demand. They cannot detect every disclosure or block a push made without running them.

After pushing, check the public GitHub pages.

- Follow the Hexagon and PDF links. Compare the version, citation details and AI disclosures with the published paper.
- Compare paper and citation counts, classifications, reverse citations and direct and indirect dependencies with the public subset of the source records. Check the rendered tables, heading links and PDF page targets.
- Recheck both email addresses on the published commit. Record the verification results privately.

## Pages preview

Open docs/index.html locally. It is a standalone page with embedded styling. To publish later, select the main branch and /docs in GitHub Pages settings. No deployment is performed by the generator.

## Provenance

The initial records and summaries were adapted from [Etsuo Kato’s earlier catalogue](https://github.com/etsuokato/kneser-tetration/tree/795501f59556cb33b8a4fe07e961880cefef6d11) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The original repository retains the releases, detailed Diderot references and verification materials.
