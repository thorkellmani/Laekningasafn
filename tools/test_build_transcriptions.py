#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Check assembly and read-only verification without tracked reading copies."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class AssemblyTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        book = self.root/'corpus/books/example'
        self.text = book/'transcription'
        self.text.mkdir(parents=True)
        (book/'book.json').write_text(json.dumps({
            'transcription': {'parts': ['first.md', 'second.md'], 'assembled': 'complete.md'},
        }))
        self.parts = ['# Þjóð\n\nfirst-'.encode(), 'second\r\n'.encode()]
        for name, content in zip(['first.md', 'second.md'], self.parts):
            (self.text/name).write_bytes(content)
        self.output = self.text/'complete.md'

    def run_builder(self, *args):
        return subprocess.run(
            [sys.executable, str(ROOT/'tools/build_transcriptions.py'),
             '--root', str(self.root), *args], capture_output=True, text=True)

    def test_missing_reading_copy_is_assembled_without_altering_bytes(self):
        result = self.run_builder()
        self.assertEqual(result.returncode, 0, result.stdout+result.stderr)
        self.assertEqual(self.output.read_bytes(), b''.join(self.parts))
        self.assertEqual(self.run_builder('--check').returncode, 0)

    def test_check_does_not_create_missing_reading_copy(self):
        result = self.run_builder('--check')
        self.assertEqual(result.returncode, 1, result.stdout+result.stderr)
        self.assertFalse(self.output.exists())

    def test_check_does_not_overwrite_stale_reading_copy(self):
        self.output.write_bytes(b'older text')
        result = self.run_builder('--check')
        self.assertEqual(result.returncode, 1, result.stdout+result.stderr)
        self.assertEqual(self.output.read_bytes(), b'older text')


if __name__ == '__main__':
    unittest.main()
