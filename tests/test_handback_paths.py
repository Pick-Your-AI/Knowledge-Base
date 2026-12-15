"""Hand-back path coverage: a vocab file must have a CODEOWNERS entry naming its lead."""
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ISSUES = "\n".join(f"  {s}: https://github.com/Pick-Your-AI/example/issues/{i}"
                   for i, s in enumerate(("index", "glossary", "codeowners", "dictionary", "llms"), 1))


class HandbackPathTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="handback-paths-")
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        for d in ("dictionary", "scripts", "vocab", ".github"):
            (self.root / d).mkdir()
        shutil.copy2(ROOT / "scripts/check_dictionary.py", self.root / "scripts/check_dictionary.py")
        for name in ("upper.json", "terms.json"):
            (self.root / "dictionary" / name).write_text('{"concepts": []}', encoding="utf-8")

    def vocab(self, name, lead="@Pick-Your-AI/lead-maintainers-example"):
        (self.root / "vocab" / f"{name}.yaml").write_text(
            f'repo: {name}\nlead: "{lead}"\nhandback: draft\nissues:\n{ISSUES}\n', encoding="utf-8")

    def codeowners(self, text):
        (self.root / ".github/CODEOWNERS").write_text(text, encoding="utf-8")

    def gate(self):
        r = subprocess.run([sys.executable, str(self.root / "scripts/check_dictionary.py")],
                           cwd=self.root, capture_output=True, text=True, timeout=30)
        return r.returncode, r.stdout

    def test_entry_naming_the_lead_passes(self):
        self.vocab("example")
        self.codeowners("/vocab/example.yaml  @Pick-Your-AI/lead-maintainers-example @Pick-Your-AI/review-leads\n")
        self.assertEqual(self.gate()[0], 0)

    def test_renamed_path_without_entry_fails(self):
        # The repository was renamed and the hand-back used its new name.
        self.vocab("example-renamed")
        self.codeowners("/vocab/example.yaml  @Pick-Your-AI/lead-maintainers-example\n")
        code, out = self.gate()
        self.assertEqual(code, 1)
        self.assertIn("vocab/example-renamed.yaml: no CODEOWNERS entry", out)
        self.assertIn("keeps its original hand-back path", out)

    def test_entry_without_the_lead_is_reported(self):
        self.vocab("example", lead="@someone-else")
        self.codeowners("/vocab/example.yaml  @Pick-Your-AI/review-leads\n")
        code, out = self.gate()
        self.assertEqual(code, 0)
        self.assertIn("is not named on its CODEOWNERS line", out)

    def test_comment_lines_do_not_count(self):
        self.vocab("example")
        self.codeowners("# /vocab/example.yaml @Pick-Your-AI/lead-maintainers-example\n")
        self.assertEqual(self.gate()[0], 1)


if __name__ == "__main__":
    unittest.main()
