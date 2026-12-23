"""Regression tests for failure detection in the portable repository validator."""
import contextlib
import io
from pathlib import Path
import shutil
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
from validate import frontmatter, validate, validate_links


class ValidatorTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.skill = self.root / 'test-skill'
        self.skill.mkdir()
        self.file = self.skill / 'SKILL.md'

    def write(self, meta):
        self.file.write_text('---\n' + meta + '\n---\n# Test\n', encoding='utf-8')
        return self.file

    def test_valid_frontmatter(self):
        frontmatter(self.write('name: test-skill\ndescription: Test skill description.'))

    def test_duplicate_yaml(self):
        with self.assertRaisesRegex(ValueError, 'duplicate YAML key'):
            frontmatter(self.write('name: test-skill\nname: test-skill\ndescription: Test.'))

    def test_folder_name_mismatch(self):
        with self.assertRaisesRegex(ValueError, 'folder/name mismatch'):
            frontmatter(self.write('name: different-skill\ndescription: Test.'))

    def test_broken_local_link(self):
        self.file.write_text('[missing](missing.md)', encoding='utf-8')
        with self.assertRaisesRegex(ValueError, 'broken local link'):
            validate_links(self.file, self.skill)

    def test_link_escaping_boundary(self):
        (self.root / 'outside.md').write_text('Outside', encoding='utf-8')
        self.file.write_text('[outside](../outside.md)', encoding='utf-8')
        with self.assertRaisesRegex(ValueError, 'link escapes project'):
            validate_links(self.file, self.skill)

    def test_rejects_source_narrative(self):
        copy_root = self.root / 'project'
        shutil.copytree(ROOT, copy_root, ignore=shutil.ignore_patterns('__pycache__', '.git', 'dist'))
        (copy_root / 'skills/mj-spin-selling/references/source-episode-01.md').write_text('Text', encoding='utf-8')
        with contextlib.redirect_stdout(io.StringIO()):
            with self.assertRaisesRegex(ValueError, 'source narrative files'):
                validate(copy_root)


if __name__ == '__main__':
    unittest.main()
