"""Exercise the command line in disposable catalogues using synthetic examples."""
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parent
OTHER = "sample" + "@" + "example.invalid"
PUBLIC = "etsuokato.r@gmail.com"
BOT = "sample" + "@users.noreply.github.com"


class CatalogueChecks(unittest.TestCase):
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


if __name__ == "__main__":
    unittest.main()
