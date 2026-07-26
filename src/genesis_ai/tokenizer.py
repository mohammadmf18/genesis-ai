"""A reversible UTF-8 byte tokenizer.

SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from collections.abc import Iterable


class UTF8ByteTokenizer:
    """Map UTF-8 bytes directly to token IDs from 0 through 255."""

    vocab_size = 256

    def encode(self, text: str) -> list[int]:
        if not isinstance(text, str):
            raise TypeError("text must be a string")
        return list(text.encode("utf-8", errors="strict"))

    def decode(self, token_ids: Iterable[int]) -> str:
        values = list(token_ids)
        if any(not isinstance(token_id, int) for token_id in values):
            raise TypeError("every token ID must be an integer")
        if any(token_id < 0 or token_id >= self.vocab_size for token_id in values):
            raise ValueError("token IDs must be between 0 and 255")
        return bytes(values).decode("utf-8", errors="strict")
