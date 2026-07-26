#!/usr/bin/env python3
"""Show reversible UTF-8 byte tokenization for English and Arabic.

SPDX-License-Identifier: MIT
"""

from __future__ import annotations

import argparse

from genesis_ai.tokenizer import UTF8ByteTokenizer


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("text", nargs="?", default="Genesis AI — مرحبًا")
    args = parser.parse_args()

    tokenizer = UTF8ByteTokenizer()
    token_ids = tokenizer.encode(args.text)
    decoded = tokenizer.decode(token_ids)

    print(f"text: {args.text}")
    print(f"characters: {len(args.text)}")
    print(f"tokens: {len(token_ids)}")
    print(f"token_ids: {token_ids}")
    print(f"round_trip: {decoded == args.text}")


if __name__ == "__main__":
    main()
