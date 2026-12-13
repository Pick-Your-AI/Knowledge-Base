"""Offline lifecycle regressions using synthetic concepts in disposable Git repos."""
import copy
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from typing import NotRequired, TypedDict

ROOT = Path(__file__).resolve().parents[1]


class Concept(TypedDict):
    id: str
    pref_label: str
    definition: str
    status: str
    deprecated_by: NotRequired[str]


class DictionaryLifecycleTests(unittest.TestCase):
    def setUp(self) -> None:
        temporary = tempfile.TemporaryDirectory(prefix='dictionary-lifecycle-')
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        for directory in ('dictionary', 'scripts', 'vocab'):
            (self.root / directory).mkdir()
        shutil.copy2(ROOT / 'scripts/check_dictionary.py', self.root / 'scripts/check_dictionary.py')
        self.documents: dict[str, list[Concept]] = {}
        for filename, prefix in (('upper.json', 'upper.'), ('terms.json', 'term.synthetic.')):
            suffixes = ('Draft', 'Frozen', 'Old') if filename == 'upper.json' else ('draft', 'frozen', 'old')
            concepts: list[Concept] = [
                {'id': prefix + suffixes[0], 'pref_label': 'Synthetic draft',
                 'definition': 'A synthetic draft meaning.', 'status': 'draft'},
                {'id': prefix + suffixes[1], 'pref_label': 'Synthetic frozen',
                 'definition': 'A synthetic frozen meaning.', 'status': 'frozen'},
                {'id': prefix + suffixes[2], 'pref_label': 'Synthetic retired',
                 'definition': 'A synthetic historical meaning.', 'status': 'deprecated',
                 'deprecated_by': prefix + suffixes[1]},
            ]
            self.documents[filename] = concepts
            self.write_concepts(filename, concepts)
        for command in (
            ['init', '-q'], ['add', 'dictionary'],
            ['-c', 'user.name=Synthetic Fixture', '-c', 'user.email=fixture@example.invalid',
             '-c', 'commit.gpgsign=false', '-c', 'core.hooksPath=/dev/null', 'commit', '-qm', 'Synthetic baseline'],
        ):
            subprocess.run(['git', '-C', str(self.root), *command], check=True, capture_output=True, text=True)
        self.base = subprocess.check_output(['git', '-C', str(self.root), 'rev-parse', 'HEAD'], text=True).strip()

    def write_concepts(self, filename: str, concepts: list[Concept]) -> None:
        (self.root / 'dictionary' / filename).write_text(json.dumps({'concepts': concepts}), encoding='utf-8')

    def run_gate(self, expected: int) -> str:
        paths = sorted((self.root / 'dictionary').glob('*.json'))
        before = {path: path.read_bytes() for path in paths}
        result = subprocess.run(
            [sys.executable, str(self.root / 'scripts/check_dictionary.py'), '--base', self.base],
            cwd=self.root, capture_output=True, text=True, timeout=30,
        )
        self.assertEqual(expected, result.returncode, result.stdout + result.stderr)
        self.assertEqual('', result.stderr)
        self.assertEqual('PASS' if expected == 0 else 'FAIL', result.stdout.splitlines()[-1])
        self.assertEqual(before, {path: path.read_bytes() for path in paths})
        return result.stdout

    def test_unchanged_draft_frozen_and_deprecated_concepts_pass(self):
        self.run_gate(0)

    def test_drafts_can_be_edited_removed_or_frozen(self):
        for filename, original in self.documents.items():
            for operation in ('edit', 'remove', 'freeze'):
                with self.subTest(filename=filename, operation=operation):
                    concepts = copy.deepcopy(original)
                    if operation == 'edit':
                        concepts[0]['definition'] = 'A revised synthetic draft meaning.'
                    elif operation == 'remove':
                        concepts.pop(0)
                    else:
                        concepts[0]['status'] = 'frozen'
                    self.write_concepts(filename, concepts)
                    self.run_gate(0)
            self.write_concepts(filename, original)

    def test_frozen_concepts_reject_edits_removal_and_draft_rollback(self):
        for filename, original in self.documents.items():
            for field, value in (('definition', 'Changed meaning'), ('pref_label', 'Changed label'), ('status', 'draft')):
                with self.subTest(filename=filename, field=field):
                    concepts = copy.deepcopy(original)
                    concepts[1][field] = value
                    self.write_concepts(filename, concepts)
                    self.assertIn('FREEZE', self.run_gate(1))
            self.write_concepts(filename, [original[0], original[2]])
            self.assertIn('frozen concept removed', self.run_gate(1))
            self.write_concepts(filename, original)

    def test_frozen_concept_can_deprecate_to_a_new_live_successor(self):
        for filename, original in self.documents.items():
            with self.subTest(filename=filename):
                concepts = copy.deepcopy(original)
                successor = dict(concepts[0], id=concepts[0]['id'] + 'replacement')
                concepts.append(successor)
                concepts[1].update(status='deprecated', deprecated_by=successor['id'])
                self.write_concepts(filename, concepts)
                self.run_gate(0)
                self.write_concepts(filename, original)

    def test_deprecation_rejects_missing_self_or_unknown_successors_and_meaning_edits(self):
        for filename, original in self.documents.items():
            for target in (None, original[1]['id'], original[1]['id'] + 'missing'):
                with self.subTest(filename=filename, target=target):
                    concepts = copy.deepcopy(original)
                    concepts[1]['status'] = 'deprecated'
                    if target is not None:
                        concepts[1]['deprecated_by'] = target
                    self.write_concepts(filename, concepts)
                    self.assertIn('deprecated', self.run_gate(1))
            concepts = copy.deepcopy(original)
            concepts[1].update(status='deprecated', deprecated_by=original[0]['id'], definition='Changed meaning')
            self.write_concepts(filename, concepts)
            self.assertIn('deprecation may only set status and deprecated_by', self.run_gate(1))
            self.write_concepts(filename, original)

    def test_deprecated_history_rejects_edits_removal_resurrection_and_retargeting(self):
        for filename, original in self.documents.items():
            for field, value in (('definition', 'Changed history'), ('pref_label', 'Changed label'),
                                 ('status', 'draft'), ('status', 'frozen'), ('deprecated_by', original[0]['id'])):
                with self.subTest(filename=filename, field=field, value=value):
                    concepts = copy.deepcopy(original)
                    concepts[2][field] = value
                    self.write_concepts(filename, concepts)
                    self.assertIn('deprecated concept changed', self.run_gate(1))
            self.write_concepts(filename, original[:2])
            self.assertIn('deprecated concept removed', self.run_gate(1))
            self.write_concepts(filename, original)


class AmbiguousLabelReportTests(unittest.TestCase):
    """The ambiguous-label check reports bare common-word labels and never fails the gate."""

    def test_bare_ambiguous_label_is_reported_not_failed(self) -> None:
        with tempfile.TemporaryDirectory(prefix='ambiguous-labels-') as name:
            root = Path(name)
            for directory in ('dictionary', 'scripts', 'vocab'):
                (root / directory).mkdir()
            shutil.copy2(ROOT / 'scripts/check_dictionary.py', root / 'scripts/check_dictionary.py')
            (root / 'dictionary/upper.json').write_text(json.dumps({'concepts': [
                {'id': 'upper.Role', 'pref_label': 'Role', 'definition': 'A synthetic role class.', 'status': 'draft'}]}))
            (root / 'dictionary/terms.json').write_text(json.dumps({'concepts': [
                {'id': 'term.synthetic.scoped', 'pref_label': 'Provider', 'alt_labels': ['scoped provider'],
                 'definition': 'A synthetic scoped meaning.', 'status': 'draft'},
                {'id': 'term.synthetic.compound', 'pref_label': 'funding provider',
                 'definition': 'A synthetic compound label.', 'status': 'draft'}]}))
            (root / 'dictionary/ambiguous_labels.json').write_text(json.dumps({'labels': {'provider': {}}}))
            result = subprocess.run([sys.executable, str(root / 'scripts/check_dictionary.py')],
                                    capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertIn("report only): 1", result.stdout)
            self.assertIn("'provider': dictionary/terms.json term.synthetic.scoped", result.stdout)
            self.assertNotIn('term.synthetic.compound', result.stdout.split('report only')[1])
