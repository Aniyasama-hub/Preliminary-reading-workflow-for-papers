from pathlib import Path
from tempfile import TemporaryDirectory
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from session_summary import record, read, summary_path


class SessionSummaryTests(unittest.TestCase):
    def test_empty_append_and_path(self):
        with TemporaryDirectory() as directory:
            cfg = {'vault_root': directory}
            self.assertEqual(read(cfg), 'No previous sessions.')
            path = record(cfg, [r'C:\private\paper.pdf'], ['guide.docx'], 'MinerU', 'Completed export')
            self.assertEqual(path, Path(directory).resolve() / 'temp/session-summary.md')
            record(cfg, ['new.pdf'], [], 'authorized-fallback', 'Pending review')
            result = read(cfg)
            self.assertIn('paper.pdf', result)
            self.assertIn('guide.docx', result)
            self.assertIn('authorized-fallback', result)
            self.assertIn('Pending review', result)
            self.assertNotIn('private', result)

    def test_sensitive_fields_not_written(self):
        with TemporaryDirectory() as directory:
            cfg = {'vault_root': directory}
            with self.assertRaises(ValueError):
                record(cfg, ['paper.pdf'], [], 'MinerU', 'email student@example.org')
            with self.assertRaises(ValueError):
                record(cfg, ['paper.pdf'], [], 'MinerU', 'token: demo')
            self.assertFalse(summary_path(cfg).exists())

    def test_reject_skill_or_git_vault(self):
        with self.assertRaises(ValueError):
            summary_path({'vault_root': str(ROOT)})
        with TemporaryDirectory() as directory:
            (Path(directory) / '.git').mkdir()
            with self.assertRaises(ValueError):
                summary_path({'vault_root': directory})
