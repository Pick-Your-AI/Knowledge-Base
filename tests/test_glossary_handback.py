"""Offline dictionary gate checks for synthetic glossary handbacks."""

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[1]


class GlossaryHandbackTests(unittest.TestCase):
    def setUp(self):
        self.root = Path(self.enterContext(tempfile.TemporaryDirectory()))
        for directory in ("dictionary", "scripts", "vocab"):
            (self.root / directory).mkdir()
        shutil.copy2(ROOT / "scripts/check_dictionary.py", self.root / "scripts/check_dictionary.py")

        self.record = {
            "id": "term.fixture.ledger_entry",
            "label": "record",
            "definition": "A written entry in a fictional ledger.",
            "upper": "upper.Document",
            "cite": "GLOSSARY.md:3",
        }
        upper_classes = [
            {
                "id": f"upper.{label}",
                "pref_label": label,
                "definition": definition,
                "status": "draft",
            }
            for label, definition in (
                ("Document", "Recorded information."),
                ("Activity", "Work carried out to produce a result."),
            )
        ]
        shared_term = {
            "id": self.record["id"],
            "pref_label": self.record["label"],
            "definition": self.record["definition"],
            "broader": [self.record["upper"]],
            "status": "draft",
        }
        for filename, concepts in (("upper.json", upper_classes), ("terms.json", [shared_term])):
            (self.root / "dictionary" / filename).write_text(
                json.dumps({"concepts": concepts}), encoding="utf-8"
            )

    def handback(self, repo, terms):
        return {
            "repo": repo,
            "lead": "@synthetic-lead",
            "handback": "ready",
            "issues": {
                section: f"https://github.com/Pick-Your-AI/{repo}/issues/{number}"
                for number, section in enumerate(("index", "glossary", "codeowners", "dictionary", "llms"), start=1)
            },
            "local_docs": {"index": "INDEX.md", "glossary": "GLOSSARY.md", "roadmap": "ROADMAP.md"},
            "terms": terms,
        }

    def write_handback(self, handback):
        path = self.root / "vocab" / f"{handback['repo']}.yaml"
        path.write_text(yaml.safe_dump(handback), encoding="utf-8")

    def run_gate(self, expected):
        result = subprocess.run(
            [sys.executable, "scripts/check_dictionary.py"],
            cwd=self.root,
            capture_output=True,
            text=True,
            timeout=30,
        )
        self.assertEqual(result.returncode, expected, result.stdout + result.stderr)
        self.assertEqual(result.stderr, "")
        self.assertTrue(result.stdout.endswith("PASS\n" if expected == 0 else "FAIL\n"), result.stdout)
        return result.stdout

    def test_ready_handbacks_allow_shared_ids_and_split_senses(self):
        recording = {
            "id": "term.fixture.recording",
            "label": "record",
            "definition": "The act of writing an entry into a fictional ledger.",
            "upper": "upper.Activity",
            "cite": "GLOSSARY.md:6",
        }
        self.write_handback(self.handback("fixture-alpha", [self.record, recording]))
        self.write_handback(self.handback("fixture-beta", [self.record]))
        self.run_gate(0)

    def test_handback_requires_namespaced_term_id(self):
        term = {**self.record, "id": "ledger_entry"}
        self.write_handback(self.handback("fixture-alpha", [term]))
        output = self.run_gate(1)
        self.assertIn("vocab/fixture-alpha.yaml terms[0]: bad id 'ledger_entry'", output)

    def test_handback_rejects_attachment_outside_upper_ontology(self):
        for upper in ("upper.Unknown", self.record["id"]):
            with self.subTest(upper=upper):
                term = {**self.record, "upper": upper}
                self.write_handback(self.handback("fixture-alpha", [term]))
                output = self.run_gate(1)
                self.assertIn(
                    "upper must be an upper.* ID from dictionary/upper.json",
                    output,
                )

    def test_ready_handback_requires_glossary_path(self):
        handback = self.handback("fixture-alpha", [self.record])
        del handback["local_docs"]["glossary"]
        self.write_handback(handback)
        output = self.run_gate(1)
        self.assertIn("vocab/fixture-alpha.yaml: handback ready requires local_docs entries for glossary", output)
