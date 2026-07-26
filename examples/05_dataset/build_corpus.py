#!/usr/bin/env python3
"""Prepare an approved project-authored bilingual sample corpus.

SPDX-License-Identifier: MIT
"""

from __future__ import annotations

import json

from genesis_ai.data import SourceRecord, manifest_as_dicts, prepare_corpus


def main() -> None:
    records = [
        SourceRecord(
            source_id="genesis-en-001",
            text="Small experiments make assumptions visible.\nMeasure before scaling.",
            license_id="CC-BY-4.0",
            permission_status="approved",
        ),
        SourceRecord(
            source_id="genesis-ar-001",
            text="التجارب الصغيرة تجعل الافتراضات واضحة.\nقِس قبل التوسع.",
            license_id="CC-BY-4.0",
            permission_status="approved",
        ),
        SourceRecord(
            source_id="genesis-en-duplicate",
            text="  Small experiments make assumptions visible.\r\nMeasure before scaling. ",
            license_id="CC-BY-4.0",
            permission_status="approved",
        ),
    ]
    corpus, manifest = prepare_corpus(records)

    print("Corpus")
    print(corpus)
    print("\nManifest")
    print(
        json.dumps(
            manifest_as_dicts(manifest),
            ensure_ascii=False,
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
