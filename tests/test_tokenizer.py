"""Tests for reversible UTF-8 byte tokenization.

SPDX-License-Identifier: MIT
"""

from __future__ import annotations

import unittest

from genesis_ai.tokenizer import UTF8ByteTokenizer


class TokenizerTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tokenizer = UTF8ByteTokenizer()

    def test_bilingual_round_trip(self) -> None:
        text = "Genesis AI — مرحبًا 🌍"
        self.assertEqual(self.tokenizer.decode(self.tokenizer.encode(text)), text)

    def test_invalid_id_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            self.tokenizer.decode([256])

    def test_incomplete_utf8_is_rejected(self) -> None:
        with self.assertRaises(UnicodeDecodeError):
            self.tokenizer.decode([0xD8])


if __name__ == "__main__":
    unittest.main()
