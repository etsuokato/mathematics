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

## Update citations and proof dependencies

Update the private citation records first. Export the public fields of published papers in English to [dependencies.yml](dependencies.yml) at the repository root. Keep the private source, review logs, revision plans and submission status outside the repository. The build reads this export and [papers.yml](papers.yml) together and generates [DEPENDENCIES.md](DEPENDENCIES.md). Correct errors in the source and repeat the export. Direct edits to the Markdown will be overwritten.

### Record the paper graph

1. Use `schema_version: 2`. Update `as_of` and match each paper’s BibTeX key, title and versioned Hexagon ID to the catalogue. Keep the paper names stable so links and review chains continue to resolve.
2. Record each citing–cited pair once in `citations`, from `source` to `target`. Preserve the printed reference and `cited_id`, including an omitted version. The `passage` and `bibliography` links point to pages in the **citing** paper’s versioned PDF. Check the page range and describe the actual use in `note`.
3. Choose the primary role from `proof`, `hypothesis`, `rederived`, `application` and `context`, giving proof use priority. Update `cited_by` for all five roles. Only proof and hypothesis links enter the acyclic dependency graph.

### Trace the results used

For each paper, collect every target reachable in two or more graph steps and remove its direct proof and hypothesis inputs. Store the remaining distinct targets in `indirect_candidates`. Keep alternative paths to the same target. A direct input may still occur within a longer path to another candidate.

Read the cited result and trace its proof, including the lemmas it uses. Record a `reviews` row for each distinct chain prefix that needs a decision. The `chain` starts with the citing paper and its direct input. Put each relevant next paper in exactly one list, using empty lists where appropriate.

| Decision | When to use it |
|---|---|
| `proof` | The specific argument uses a result from the next paper. |
| `hypothesis` | The next result verifies an application condition only. |
| `stop` | The selected argument does not use that result. Close this branch and continue checking alternative routes. |

Give a single-line `reason` naming the results and explaining the decisions. For example, the relative entropy survey uses the upper bound in KL-I2 Theorem 7.1(2). KL-I2 Theorem 1 uses KL-H, but the upper-bound proof derives its own estimate. The branch through KL-I2 therefore stops at KL-H. An independent alternative proof does not cancel a derivation that the paper actually invokes.

Partition the candidates into three disjoint lists. Use `confirmed_proof` when at least one complete proof path survives. Use `confirmed_hypothesis` when every surviving path involves a hypothesis edge or decision. Use `excluded` when all paths stop. Include all four lists even when empty.

On a revision or citation change, revisit affected chains in both directions, including papers that use the revised result. Remove obsolete decisions. Update `reviewed_versions` with the versioned IDs examined for every paper. The build checks coverage, consistency and version agreement. It cannot decide whether a mathematical reason is sound.

## Generate the catalogue

Run these commands from the repository root with Python 3.10 or newer.

```sh
python -m pip install -r requirements.txt
python build.py
python build.py --check
```

The generator writes `DEPENDENCIES.md`, `README.md`, `PAPERS.md`, `AI-DISCLOSURE.md`, `references.bib`, the topic pages and `docs/index.html`. Remove obsolete topic files if a slug changes. Verify external links and claims separately.

## Check before and after publishing

Run these checks from a clean checkout with the Python environment outside the repository. The normal build checks working files and proposed outputs before writing generated files. The following checks do not regenerate anything.

```sh
python build.py --check-privacy
python build.py --check
python -B -m unittest -v test_build
```

- `--check-privacy` scans tracked working files and non-ignored additions. In a source copy without Git it scans the directory. Keep unrelated files outside the checkout. This command also validates the dependency graph, review coverage, reverse citations and result lists.
- `--check` also compares every generated output, including `DEPENDENCIES.md`, with the expected content. If an output is stale, check the inputs and run `python build.py` again.
- Run `python -B -m unittest -v test_build.DependencyChecks` for the 14 dependency regression tests alone. They use temporary copies and cover review decisions, version changes, graph integrity, privacy and stale Markdown.
- Errors stop the check. Review warnings about wording or unfamiliar links before publishing. The checks flag unexpected paths and YAML fields, unapproved addresses, draft labels and common private references. Review any change to the public file list, schema or approved research address in `build.py` along with the tests.

Stage only intended files. Include the catalogue, generated pages, bibliography and both dependency files together when they change. Review the message, diff, public files and any PDF metadata manually. Use only the research address for public contact and GitHub noreply addresses for both Git identities.

1. Before committing, run `python build.py --check-commit`. This reads the Git index and proposed author and committer identities. Unstaged edits cannot hide a staged value.
2. After committing, run `python build.py --check-commit HEAD` before pushing. This checks the recorded identities, message and complete file snapshot. Check each outgoing commit by revision if there are several. A later deletion leaves earlier commits visible.
3. For API updates, check the proposed snapshot locally before uploading. Verify the resulting tree, message and both identities before updating the public branch. Repeat the checks after any change.

The commit checks inspect privacy and Git identities. Run the working-tree checks separately to validate the graph and generated output. These commands run on demand. They cannot detect every disclosure or block a push made without running them.

After pushing, check the public GitHub pages.

- Follow the Hexagon and PDF links. Compare the version, citation details and AI disclosures with the published paper.
- Compare paper and citation counts, classifications, reverse citations and direct inputs with the public subset of the source records. Verify indirect candidates, confirmed proof inputs, hypothesis-only inputs and exclusions against each branch decision and its reason. Check the rendered tables, heading links and PDF page targets.
- Recheck both email addresses on the published commit. Record the verification results privately.

## Pages preview

Open docs/index.html locally. It is a standalone page with embedded styling. To publish later, select the main branch and /docs in GitHub Pages settings. No deployment is performed by the generator.

## Provenance

The initial records and summaries were adapted from [Etsuo Kato’s earlier catalogue](https://github.com/etsuokato/kneser-tetration/tree/795501f59556cb33b8a4fe07e961880cefef6d11) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The original repository retains the releases, detailed Diderot references and verification materials.
