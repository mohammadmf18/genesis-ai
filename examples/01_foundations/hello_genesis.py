#!/usr/bin/env python3
"""Inspect a minimal reproducible runtime record.

SPDX-License-Identifier: MIT
"""

from __future__ import annotations

import hashlib
import json
import platform
import sys


def main() -> None:
    message = "Genesis AI — جينيسس للذكاء الاصطناعي"
    encoded = message.encode("utf-8")
    record = {
        "python": platform.python_version(),
        "implementation": platform.python_implementation(),
        "platform": platform.system(),
        "utf8_bytes": len(encoded),
        "round_trip": encoded.decode("utf-8") == message,
        "sha256": hashlib.sha256(encoded).hexdigest(),
        "byte_order": sys.byteorder,
    }
    print(json.dumps(record, ensure_ascii=False, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
