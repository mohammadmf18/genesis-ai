"""Auditable preparation for tiny, explicitly permitted text samples.

SPDX-License-Identifier: MIT
"""

from __future__ import annotations

import hashlib
import re
import unicodedata
from dataclasses import asdict, dataclass


@dataclass(frozen=True)
class SourceRecord:
    """A text source with the minimum rights and provenance metadata."""

    source_id: str
    text: str
    license_id: str
    permission_status: str
    origin: str = "project-authored"


@dataclass(frozen=True)
class ManifestEntry:
    source_id: str
    origin: str
    license_id: str
    sha256: str
    included: bool
    duplicate_of: str | None
    characters: int


def normalize_text(text: str) -> str:
    """Normalize Unicode and whitespace while retaining line boundaries."""

    if not isinstance(text, str):
        raise TypeError("text must be a string")
    normalized = unicodedata.normalize("NFC", text).replace("\r\n", "\n").replace("\r", "\n")
    lines = [re.sub(r"[^\S\n]+", " ", line).strip() for line in normalized.split("\n")]
    return "\n".join(line for line in lines if line).strip()


def prepare_corpus(records: list[SourceRecord]) -> tuple[str, list[ManifestEntry]]:
    """Return a deduplicated corpus and manifest for approved records."""

    if not records:
        raise ValueError("records must not be empty")

    documents: list[str] = []
    manifest: list[ManifestEntry] = []
    seen_hashes: dict[str, str] = {}

    for record in records:
        if record.permission_status != "approved":
            raise ValueError(f"source {record.source_id!r} is not approved")
        if not record.license_id.strip():
            raise ValueError(f"source {record.source_id!r} has no license identifier")
        text = normalize_text(record.text)
        if not text:
            raise ValueError(f"source {record.source_id!r} is empty after normalization")
        digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
        duplicate_of = seen_hashes.get(digest)
        included = duplicate_of is None
        if included:
            seen_hashes[digest] = record.source_id
            documents.append(text)
        manifest.append(
            ManifestEntry(
                source_id=record.source_id,
                origin=record.origin,
                license_id=record.license_id,
                sha256=digest,
                included=included,
                duplicate_of=duplicate_of,
                characters=len(text),
            )
        )

    return "\n\n".join(documents), manifest


def manifest_as_dicts(entries: list[ManifestEntry]) -> list[dict[str, object]]:
    return [asdict(entry) for entry in entries]
