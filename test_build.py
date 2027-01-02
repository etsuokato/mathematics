"""Exercise the command line in disposable catalogues using synthetic examples."""
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

import yaml

ROOT = Path(__file__).resolve().parent
OTHER = "sample" + "@" + "example.invalid"
PUBLIC = yaml.safe_load((ROOT / "papers.yml").read_text(encoding="utf-8"))["contact"]
BOT = "sample" + "@users.noreply.github.com"


class BuildCase(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        for name in ("build.py", "template.html", "papers.yml", "dependencies.yml"):
            shutil.copy(ROOT / name, self.root)
        self.env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
        for role in ("AUTHOR", "COMMITTER"):
            self.env[f"GIT_{role}_NAME"] = "Test"
            self.env[f"GIT_{role}_EMAIL"] = BOT

    def run_cli(self, *args, error=None):
        result = subprocess.run([sys.executable, "build.py", *args], cwd=self.root,
                                env=self.env, capture_output=True, text=True)
        log = result.stdout + result.stderr
        self.assertNotIn(OTHER, log)
        if error is None:
            self.assertEqual(result.returncode, 0, log)
        else:
            self.assertNotEqual(result.returncode, 0, log)
            self.assertIn(error, log)
        return log

    def git(self, *args):
        subprocess.run(["git", *args], cwd=self.root, env=self.env,
                       capture_output=True, check=True)


class CatalogueChecks(BuildCase):
    def test_build_and_stale_output(self):
        self.run_cli()
        self.run_cli("--check")
        (self.root / "README.md").write_text("old")
        self.run_cli("--check", error="Regenerate README.md")

    def test_contact_independent_of_yaml(self):
        path = self.root / "papers.yml"
        path.write_text(path.read_text().replace(PUBLIC, OTHER))
        self.run_cli(error="unapproved email")
        self.assertFalse((self.root / "README.md").exists())

    def test_historical_patterns(self):
        for value in ("Manuscript version " + "2.3.4", "reviewed versions " + "0.2–0.9",
                      "drafts " + "v0" + ".1 through v" + "0.6", "Draft " + "3"):
            with self.subTest(value=value):
                (self.root / "AI-DISCLOSURE.md").write_text(value)
                log = self.run_cli("--check-privacy", error="draft label")
                self.assertNotIn(value, log)

    def test_wrapped_draft_labels(self):
        for value in ("Manuscript version\n2.3.4", "Revision:\r\n  2.3",
                      "Draft\n#3", "reviewed versions\n  0.2–0.9",
                      "NumPy version " + "2.1 and manuscript version\n2.3"):
            with self.subTest(value=value):
                (self.root / "AI-DISCLOSURE.md").write_text("Heading\n" + value)
                log = self.run_cli("--check-privacy", error="draft label")
                self.assertIn("AI-DISCLOSURE.md:2:", log)
                self.assertNotIn("2.3", log)

    def test_software_version_labels(self):
        for value in ("NumPy version 2.1", "SciPy VERSION: 1.14.1",
                      "Python\nversion 3.12", "SymPy version\n1.14",
                      "python-flint version v0.9.0", "FLINT version 3.1"):
            with self.subTest(value=value):
                (self.root / "AI-DISCLOSURE.md").write_text(value)
                self.run_cli("--check-privacy")

    def test_public_numbers(self):
        (self.root / "README.md").write_text(
            "GPT-6.3 Astra, Claude Opus 5.6, Python version " + "3.12.16, python-flint 0.9.0, "
            "Theorem 2.1, 2701.00909v1, 0.25")
        self.run_cli("--check-privacy")

    def test_extra_fields_and_files(self):
        for filename in ("papers.yml", "dependencies.yml"):
            path = self.root / filename
            original = path.read_text()
            path.write_text(original + "\nworkflow_state: ready\n")
            self.run_cli("--check", error="unexpected fields")
            path.write_text(original)
        (self.root / "extra.yaml").write_text("test")
        self.run_cli("--check-privacy", error="unexpected file")

    def test_bibliography_note_and_duplicate_key(self):
        path = self.root / "papers.yml"
        original = path.read_text()
        for change in (original.replace("- key:", "- note: extra\\n  key:", 1),
                       original + "\\ncontact: " + PUBLIC + "\\n"):
            path.write_text(change)
            self.run_cli(error="unexpected fields")

    def test_unlisted_topic(self):
        (self.root / "topics").mkdir()
        (self.root / "topics" / "other.md").write_text("example")
        self.run_cli("--check-privacy", error="unexpected topic")

    def test_private_values(self):
        for value in (OTHER, OTHER.replace("@", "%40"), "/" + "home/example",
                      "C:" + "\\Users\\Example", "sandbox" + ":example",
                      "https://" + "chatgpt.com" + "/c/example", "libfile" + "_example"):
            with self.subTest(value=value):
                (self.root / "DEPENDENCIES.md").write_text(value)
                log = self.run_cli("--check-privacy", error="ERROR")
                self.assertNotIn(value, log)

    def test_warning_is_nonfatal(self):
        (self.root / "README.md").write_text("TO" + "DO")
        self.assertIn("WARNING", self.run_cli("--check-privacy"))

    def test_index_and_recorded_commit(self):
        self.git("init", "-q")
        self.git("add", ".")
        self.run_cli("--check-commit")
        file = self.root / "README.md"
        file.write_text(OTHER)
        self.git("add", "README.md")
        file.write_text("safe")
        self.run_cli("--check-commit", error="unapproved email")
        self.git("add", "README.md")
        self.git("commit", "-qm", OTHER)
        self.run_cli("--check-commit", "HEAD", error="message")
        for role in ("AUTHOR", "COMMITTER"):
            key = f"GIT_{role}_EMAIL"
            self.env[key] = OTHER
            self.run_cli("--check-commit", error="noreply")
            self.git("commit", "--allow-empty", "-qm", "Test identity")
            self.env[key] = BOT
            self.run_cli("--check-commit", "HEAD", error="noreply")


class DependencyChecks(BuildCase):
    """A cites B. B uses C, D and E, but A needs only C and a condition from D."""

    def setUp(self):
        super().setUp()
        self.path = self.root / "dependencies.yml"
        catalogue = yaml.safe_load((self.root / "papers.yml").read_text(encoding="utf-8"))
        self.dep = yaml.safe_load(self.path.read_text(encoding="utf-8"))

        # Retain catalogue metadata, replacing the publication graph in the copy.
        nodes = {}
        catalogue["papers"] = []
        for i, name in enumerate("ABCDE", 1):
            record = dict(key=name, hexagon=f"2501.{i:05d}v2", title=f"Example {name}")
            catalogue["papers"].append(dict(
                record, topic=next(iter(catalogue["topics"])), year=2025,
                summary="Example", text_origin="Example", human_understanding="Example",
                ai="Example"))
            nodes[name] = dict(record, cited_by=[], indirect_candidates=[],
                               confirmed_proof=[], confirmed_hypothesis=[], excluded=[])
        self.write_yaml(self.root / "papers.yml", catalogue)
        nodes["A"].update(indirect_candidates=["C", "D", "E"], confirmed_proof=["C"],
                          confirmed_hypothesis=["D"], excluded=["E"])
        self.review = dict(chain=["A", "B"], proof=["C"], hypothesis=["D"], stop=["E"],
                           reason="Theorem 1 uses C under a condition from D. Only Theorem 2 uses E.")
        self.dep.update(papers=nodes, citations=[], reviews=[self.review],
                        reviewed_versions={n: p["hexagon"] for n, p in nodes.items()})
        self.add_citation("A", "B")
        for target in "CDE":
            self.add_citation("B", target)
        self.reverse = self.add_citation("B", "A", role="context")
        self.write_yaml(self.path, self.dep)
        self.run_cli()

    @staticmethod
    def write_yaml(path, data):
        path.write_text(yaml.safe_dump(data, sort_keys=False, allow_unicode=True), encoding="utf-8")

    def add_citation(self, source, target, role="proof"):
        nodes = self.dep["papers"]
        pdf = f"https://hexagonmath.org/pdf/{nodes[source]['hexagon']}#page="
        entry = dict(source=source, target=target, role=role, reference=f"[{target}]",
                     cited_id=nodes[target]["hexagon"], pages="1", passage=pdf + "1",
                     bibliography=pdf + "2", note="Example citation")
        nodes[target]["cited_by"].append(source)
        self.dep["citations"].append(entry)
        return entry

    def reject(self, error):
        self.write_yaml(self.path, self.dep)
        self.run_cli("--check", error=error)

    def test_missing_review(self):
        self.dep["reviews"].clear()
        self.reject("missing theorem review")

    def test_duplicate_review(self):
        self.dep["reviews"].append(self.review.copy())
        self.reject("duplicate or incomplete theorem review")

    def test_empty_reason(self):
        self.review["reason"] = ""
        self.reject("duplicate or incomplete theorem review")

    def test_conflicting_branch_decisions(self):
        self.review["proof"].append("E")
        self.reject("inconsistent dependency list")

    def test_missing_branch_decision(self):
        self.review["stop"].clear()
        self.reject("inconsistent dependency list")

    def test_excluded_candidate_as_proof(self):
        self.dep["papers"]["A"]["confirmed_proof"].append("E")
        self.reject("inconsistent dependency list")

    def test_missing_hypothesis_input(self):
        self.dep["papers"]["A"]["confirmed_hypothesis"].clear()
        self.reject("inconsistent dependency list")

    def test_stale_reviewed_version(self):
        self.dep["reviewed_versions"]["B"] = "2501.00002v1"
        self.reject("release changed")

    def test_missing_reverse_citation(self):
        self.dep["papers"]["A"]["cited_by"].clear()
        self.reject("inconsistent dependency list")

    def test_dependency_cycle(self):
        self.reverse["role"] = "proof"
        self.reject("dependency cycle")

    def test_incorrect_pdf_source(self):
        self.reverse["passage"] = self.dep["citations"][0]["passage"]
        self.reject("incorrect PDF source")

    def test_unexpected_review_field(self):
        self.review["secret"] = "example"
        self.reject("unexpected fields")

    def test_unapproved_email_in_reason(self):
        self.review["reason"] = OTHER
        self.reject("unapproved email")

    def test_stale_dependency_markdown(self):
        self.run_cli("--check")
        output = self.root / "DEPENDENCIES.md"
        self.assertIn(self.review["reason"], output.read_text(encoding="utf-8"))
        output.write_text("old", encoding="utf-8")
        self.run_cli("--check", error="Regenerate DEPENDENCIES.md")
        self.assertEqual(output.read_text(encoding="utf-8"), "old")


if __name__ == "__main__":
    unittest.main()
