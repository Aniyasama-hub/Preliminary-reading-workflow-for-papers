from pathlib import Path
import json
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from mineru_to_origin import convert


class OriginTests(unittest.TestCase):
    def test_metadata_and_unknown_pages(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            extracted = root / 'extracted'
            extracted.mkdir()
            (root / 'paper.pdf').write_bytes(b'fixture')
            (extracted / 'full.md').write_text('Header\n\n# Results\n\nA result.\n\nUnknown.', encoding='utf-8')
            rows = [{'type': 'header', 'text': 'Header', 'page_idx': 0},
                    {'type': 'text', 'text': 'Results', 'page_idx': 1},
                    {'type': 'text', 'text': 'A result.', 'page_idx': 1}]
            (extracted / 'content_list.json').write_text(json.dumps(rows), encoding='utf-8')
            mapping = convert(extracted, root, 'paper.pdf')
            origin = (root / '01.英文原文.md').read_text(encoding='utf-8')
            self.assertNotIn('Header', origin)
            self.assertIn('id:P-002 page:2', origin)
            self.assertIn('id:P-003 page:null', origin)
            self.assertEqual(mapping['P-002']['section'], 'Results')
            self.assertEqual(mapping['P-003']['pages'], [])
            self.assertEqual(json.loads((root / '.paper-workflow/page-map.json').read_text(encoding='utf-8')), mapping)
            with self.assertRaises(FileExistsError):
                convert(extracted, root, 'paper.pdf')

    def test_no_json(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            source = root / 'paper.md'
            source.write_text('First paragraph.\n\nSecond paragraph.', encoding='utf-8')
            mapping = convert(source, root, 'paper.md')
            self.assertEqual([row['pages'] for row in mapping.values()], [[], []])
