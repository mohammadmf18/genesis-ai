"""Tests for tiny corpus preparation.

SPDX-License-Identifier: MIT
"""

from __future__ import annotations

import unittest

from genesis_ai.data import SourceRecord, normalize_text, prepare_corpus


class DataTests(unittest.TestCase):
    def test_normalization_and_exact_deduplication(self) -> None:
        records = [
            SourceRecord("one", "Hello  world\r\nمرحبا", "CC-BY-4.0", "approved"),
            SourceRecord("two", " Hello world\nمرحبا ", "CC-BY-4.0", "approved"),
        ]
        corpus, manifest = prepare_corpus(records)
        self.assertEqual(corpus, "Hello world\nمرحبا")
        self.assertTrue(manifest[0].included)
        self.assertFalse(manifest[1].included)
        self.assertEqual(manifest[1].duplicate_of, "one")

    def test_unapproved_source_is_rejected(self) -> None:
        record = SourceRecord("blocked", "text", "unknown", "pending")
        with self.assertRaisesRegex(ValueError, "not approved"):
            prepare_corpus([record])

    def test_unicode_is_normalized(self) -> None:
        self.assertEqual(normalize_text("Cafe\u0301"), "Café")


if __name__ == "__main__":
    unittest.main()
