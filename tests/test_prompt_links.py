"""Offline link checker behavior against disposable Git inventories."""
import importlib.util
from pathlib import Path
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('prompt_links', ROOT / 'scripts/prompt_links.py')
module = importlib.util.module_from_spec(spec)
import sys
sys.modules[spec.name] = module
spec.loader.exec_module(module)


class PromptLinkTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        subprocess.run(['git', 'init', '-q', str(self.root)], check=True)

    def put(self, name, text):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding='utf-8')

    def scan(self):
        return module.scan(self.root)

    def test_paths_fragments_references_images_and_case(self):
        self.put('prompts/Target.md', '# Hello!\n# Hello!\n<a name="stable"></a>\n<div id="other"></div>\n```\n# Hidden\n```\n')
        self.put('prompts/pic.png', 'image')
        self.put('README.md', '[one](prompts/Target.md#hello) [two][ref] ![pic](prompts/pic.png)\n'
                 '[ref]: prompts/Target.md#hello-1\n'
                 '[explicit](prompts/Target.md#stable) [other](prompts/Target.md#other)\n'
                 '[case](prompts/target.md) [bad](prompts/Target.md#hidden)\n'
                 '<img src="prompts/pic.png">\n')
        broken = [f for f in self.scan() if f.status == 'broken']
        self.assertEqual([(f.line, f.target) for f in broken], [(4, 'prompts/Target.md#hidden'), (4, 'prompts/target.md')])

    def test_deleted_destination_in_unchanged_referrers(self):
        self.put('README.md', '[prompt](prompts/target.md)\n')
        self.put('prompts/README.md', '[prompt](target.md)\n')
        self.put('prompts/target.md', '# Target\n')
        subprocess.run(['git', '-C', str(self.root), 'add', '.'], check=True)
        before = [(self.root / p).read_bytes() for p in ('README.md', 'prompts/README.md')]
        self.assertFalse([f for f in self.scan() if f.status == 'broken'])
        (self.root / 'prompts/target.md').unlink()
        broken = [f for f in self.scan() if f.status == 'broken']
        self.assertEqual([(f.file, f.line) for f in broken], [('README.md', 1), ('prompts/README.md', 1)])
        self.assertTrue(all(f.target and f.repair for f in broken))
        self.assertEqual(before, [(self.root / p).read_bytes() for p in ('README.md', 'prompts/README.md')])
        self.put('prompts/target.md', '# Target\n')
        self.assertFalse([f for f in self.scan() if f.status == 'broken'])

    def test_external_unsupported_and_scripts(self):
        self.put('scripts/run.py', 'pass\n')
        self.put('one/duplicate.sh', '')
        self.put('two/duplicate.sh', '')
        self.put('README.md', '[web](https://example.com/a) [template]({name}.md)\n'
                 '```sh\npython scripts/run.py\nduplicate.sh\nmissing.py\n[not a link](absent.md)\n```\n'
                 '<!-- [hidden](missing.md) -->\n[undefined][label]\n')
        findings = self.scan()
        self.assertFalse([f for f in findings if f.status == 'broken'])
        self.assertEqual([(f.rule, f.target, f.status) for f in findings], [
            ('link', 'https://example.com/a', 'unverified'), ('link', '{name}.md', 'unsupported'),
            ('script', 'duplicate.sh', 'unverified'), ('script', 'missing.py', 'unverified')])


if __name__ == '__main__':
    unittest.main()
