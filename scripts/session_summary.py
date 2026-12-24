"""Read and append privacy-reviewed session summaries outside the skill."""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
from pathlib import Path, PureWindowsPath
import os
import re

from workflow_config import load_config
from scan_release import JWT, ASSIGN

SKILL_ROOT = Path(__file__).resolve().parents[1]
SENSITIVE = re.compile(
    r'[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}|https?://|'
    r'(?i:token|password|secret|api[_ -]?key|authorization)\s*[:=]|'
    r'(?i:bearer)\s+\S+|\b[0-9]{11,}\b|[A-Za-z0-9_-]{32,}'
)


def summary_path(config: dict) -> Path:
    if not config.get('vault_root'):
        raise ValueError('Configure vault_root first.')
    vault = Path(config['vault_root']).resolve()
    path = (vault / 'temp/session-summary.md').resolve()
    if not path.is_relative_to(vault) or path.is_relative_to(SKILL_ROOT):
        raise ValueError('Session summary must be outside the skill and inside vault_root.')
    if any((parent / '.git').exists() for parent in path.parents):
        raise ValueError('Session summary requires a vault outside Git.')
    return path


def safe_text(value: str) -> str:
    value = value.strip()
    raw = value.encode('utf-8')
    known_secret = os.environ.get('MINERU_API_KEY')
    if (SENSITIVE.search(value) or JWT.search(raw) or ASSIGN.search(raw)
            or (known_secret and known_secret in value)
            or any(ord(char) < 32 for char in value)):
        raise ValueError('Session fields contain sensitive or multiline data; use sanitized labels.')
    return value


def record(config: dict, inputs: list[str], outputs: list[str], mode: str, summary: str) -> Path:
    path = summary_path(config)
    # Store filename labels only, discarding Windows and POSIX directory components.
    def labels(files):
        return [safe_text(PureWindowsPath(file).name) for file in files]

    input_names = labels(inputs)
    output_names = labels(outputs)
    mode = safe_text(mode)
    summary = safe_text(summary)
    if not summary or not mode:
        raise ValueError('Mode and summary are required.')
    stamp = datetime.now(timezone.utc).isoformat(timespec='seconds')
    entry = (
        f"\n## {stamp}\n\n"
        f"- Inputs: {', '.join(input_names) or '(none)'}\n"
        f"- Outputs: {', '.join(output_names) or '(none)'}\n"
        f"- Mode: {mode}\n"
        f"- Summary: {summary}\n"
    )
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('a', encoding='utf-8') as stream:
        stream.write(entry)
    return path


def read(config: dict) -> str:
    path = summary_path(config)
    return path.read_text(encoding='utf-8') if path.is_file() else 'No previous sessions.'


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    for action in ('read', 'record'):
        command = sub.add_parser(action)
        command.add_argument('--config', type=Path)
        if action == 'record':
            command.add_argument('--input', action='append', default=[])
            command.add_argument('--output', action='append', default=[])
            command.add_argument('--mode', required=True, choices=['MinerU', 'authorized-fallback', 'native-markdown', 'mixed', 'incomplete'])
            command.add_argument('--summary', required=True)
    args = parser.parse_args()
    try:
        config = load_config(args.config)
        if args.command == 'read':
            print(read(config))
        else:
            record(config, args.input, args.output, args.mode, args.summary)
            print('Session recorded.')
        return 0
    except (OSError, ValueError):
        print('Session summary failed. Check vault configuration and privacy-reviewed fields.')
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
