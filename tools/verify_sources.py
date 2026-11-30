#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Verify binary evidence against each book's recorded SHA-256 checksums."""
import argparse
import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
POINTER = b'version https://git-lfs.github.com/spec/v1'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--require-lfs', action='store_true', help='fail if any binary is missing or an LFS pointer')
    args = parser.parse_args()
    failed = False
    checked = skipped = 0
    for manifest in sorted((ROOT / 'books').glob('*/checksums.sha256')):
        for line in manifest.read_text().splitlines():
            digest, relative = line.split('  ', 1)
            path = (manifest.parent / relative).resolve()
            if not path.is_relative_to(manifest.parent.resolve()):
                raise ValueError(f'Checksum path escapes book folder: {relative}')
            if not path.exists():
                print(f'MISSING: {path.relative_to(ROOT)}')
                skipped += 1
                failed |= args.require_lfs
                continue
            with path.open('rb') as stream:
                is_pointer = stream.read(128).startswith(POINTER)
            if is_pointer:
                print(f'LFS pointer; download with git lfs pull: {path.relative_to(ROOT)}')
                skipped += 1
                failed |= args.require_lfs
                continue
            hasher = hashlib.sha256()
            with path.open('rb') as stream:
                for block in iter(lambda: stream.read(1024 * 1024), b''):
                    hasher.update(block)
            actual = hasher.hexdigest()
            checked += 1
            if actual != digest:
                print(f'CHECKSUM MISMATCH: {path.relative_to(ROOT)}')
                failed = True
    print(f'Checked {checked} binaries; {skipped} unavailable; {"FAILED" if failed else "OK"}.')
    return int(failed)


if __name__ == '__main__':
    raise SystemExit(main())
