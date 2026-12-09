#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Assemble reading copies from ordered editable parts without altering bytes."""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=ROOT, help='repository root')
    parser.add_argument('--check', action='store_true', help='report stale output without writing')
    args = parser.parse_args()
    root = args.root.resolve()
    failed = False
    for manifest in sorted((root / 'corpus/books').glob('*/book.json')):
        metadata = json.loads(manifest.read_text())
        folder = manifest.parent / 'transcription'
        parts = metadata['transcription']['parts']
        if len(parts) != len(set(parts)):
            raise ValueError(f'Duplicate text part in {manifest}')
        paths = [(folder / part).resolve() for part in parts]
        if any(not path.is_relative_to(folder.resolve()) for path in paths):
            raise ValueError(f'Text part outside transcription folder in {manifest}')
        text = b''.join(path.read_bytes() for path in paths)
        output = folder / metadata['transcription']['assembled']
        if args.check:
            matches = output.is_file() and output.read_bytes() == text
            print(f'{manifest.parent.name}: {"current" if matches else "STALE"} ({len(parts)} parts)')
            failed |= not matches
        else:
            output.write_bytes(text)
            print(f'{manifest.parent.name}: assembled {len(parts)} parts into {output.relative_to(root)}')
    return int(failed)


if __name__ == '__main__':
    raise SystemExit(main())
