#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Ensure source metadata cannot disagree with otherwise-valid binary hashes."""
import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class SourceMetadataTests(unittest.TestCase):
    def verify(self, metadata_hash=None, omit_pdf=False, omit_manifest=False):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            book = root/'corpus/books/example'
            (book/'source').mkdir(parents=True)
            content = b'%PDF - fixture bytes, not a historical source\n'
            digest = hashlib.sha256(content).hexdigest()
            (book/'source/example.pdf').write_bytes(content)
            (book/'book.json').write_text(json.dumps({'source': {
                'pdf': 'source/example.pdf', 'sha256': metadata_hash or digest}}))
            if not omit_manifest:
                (book/'checksums.sha256').write_text('' if omit_pdf else digest+'  source/example.pdf\n')
            return subprocess.run([sys.executable, str(ROOT/'tools/verify_sources.py'),
                                   '--root', str(root), '--require-lfs'],
                                  capture_output=True, text=True)

    def test_matching_metadata_and_binary_pass(self):
        result = self.verify()
        self.assertEqual(result.returncode, 0, result.stdout+result.stderr)
        self.assertIn('Checked 1 binaries', result.stdout)

    def test_stale_metadata_hash_fails_even_when_binary_matches_manifest(self):
        result = self.verify(metadata_hash='0'*64)
        self.assertEqual(result.returncode, 1, result.stdout+result.stderr)
        self.assertIn('SOURCE METADATA DISAGREEMENT', result.stdout)
        self.assertNotIn('CHECKSUM MISMATCH', result.stdout)

    def test_unlisted_source_pdf_is_not_silently_unverified(self):
        result = self.verify(omit_pdf=True)
        self.assertEqual(result.returncode, 1, result.stdout+result.stderr)
        self.assertIn('SOURCE METADATA DISAGREEMENT', result.stdout)

    def test_new_book_without_a_manifest_is_not_silently_skipped(self):
        result = self.verify(omit_manifest=True)
        self.assertEqual(result.returncode, 1, result.stdout+result.stderr)
        self.assertIn('MISSING CHECKSUM MANIFEST', result.stdout)


if __name__ == '__main__':
    unittest.main()
