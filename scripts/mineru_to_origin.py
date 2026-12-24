"""Convert MinerU Markdown into anchored source text and a hidden page map."""
from __future__ import annotations

import argparse
from collections import defaultdict
import json
from pathlib import Path
import re


def normalize(text):
    return re.sub(r'\s+', ' ', text).strip()


def metadata(folder):
    pages = defaultdict(set)
    noise = set()
    for path in sorted(folder.glob('*content_list.json')):
        rows = json.loads(path.read_text(encoding='utf-8-sig'))
        if not isinstance(rows, list):
            continue
        for row in rows:
            value = row.get('text')
            page = row.get('page_idx')
            if not isinstance(value, str):
                continue
            key = normalize(value)
            if row.get('type') in {'header', 'footer', 'page_number'}:
                noise.add(key)
            elif type(page) is int and page >= 0:
                pages[key].add(page + 1)
    for path in sorted(folder.glob('*middle.json')):
        data = json.loads(path.read_text(encoding='utf-8-sig'))
        for page in data.get('pdf_info', []):
            index = page.get('page_idx')
            if type(index) is not int or index < 0:
                continue
            for field in ('para_blocks', 'discarded_blocks'):
                for block in page.get(field, []):
                    value = normalize(' '.join(
                        span.get('content', '') for line in block.get('lines', [])
                        for span in line.get('spans', []) if isinstance(span.get('content'), str)))
                    if value and block.get('type') in {'header', 'footer', 'page_number'}:
                        noise.add(value)
                    elif value and field == 'para_blocks':
                        pages[value].add(index + 1)
    return pages, noise


def convert(extracted, output, source_file):
    extracted, output = Path(extracted).resolve(), Path(output).resolve()
    candidates = sorted(extracted.rglob('*.md')) if extracted.is_dir() else [extracted]
    preferred = [p for p in candidates if p.name == 'full.md']
    candidates = preferred or candidates
    if len(candidates) != 1:
        raise ValueError('Select exactly one MinerU Markdown file')
    source = Path(source_file)
    if source.is_absolute() or '..' in source.parts or not (output / source).is_file():
        raise ValueError('source_file must identify an existing paper-relative file')
    markdown = candidates[0]
    pages, noise = metadata(markdown.parent)
    blocks = re.split(r'\n[ \t]*\n+', markdown.read_text(encoding='utf-8-sig').strip())
    mapping = {}
    result = []
    section = 'Front matter'
    for block in blocks:
        key = normalize(block)
        if not key or (key in noise and key not in pages):
            continue
        heading = re.match(r'^#{1,6}\s+(.+)$', block)
        if heading:
            section = heading[1]
            key = normalize(section)
        locations = sorted(pages.get(key, []))
        # Ambiguous repeated text cannot establish a unique source page.
        locations = locations if len(locations) == 1 else []
        pid = f'P-{len(mapping)+1:03d}'
        result.append(f'<!-- id:{pid} page:{locations[0] if locations else "null"} -->\n{block}')
        mapping[pid] = {'source_file': source.as_posix(), 'pages': locations, 'section': section}
    if not mapping:
        raise ValueError('No source paragraphs found')
    hidden = output / '.paper-workflow'
    hidden.mkdir(parents=True, exist_ok=True)
    origin = output / '01.英文原文.md'
    page_map = hidden / 'page-map.json'
    if origin.exists() or page_map.exists():
        raise FileExistsError('Use a fresh archive or review existing source and map before replacement')
    origin.write_text('\n\n'.join(result) + '\n', encoding='utf-8')
    page_map.write_text(json.dumps(mapping, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    return mapping


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('extracted', type=Path)
    parser.add_argument('--output', required=True, type=Path)
    parser.add_argument('--source-file', required=True)
    args = parser.parse_args()
    convert(args.extracted, args.output, args.source_file)


if __name__ == '__main__':
    main()
