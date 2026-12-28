"""Manifest and SHA-256 provenance utilities (v3 Section 5)."""

from __future__ import annotations

import csv
import hashlib
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import List, Optional

MANIFEST_COLUMNS = [
    "logical_id",
    "source_url",
    "doi",
    "version",
    "access_date",
    "licence",
    "bytes",
    "sha256",
    "drive_path",
    "drive_file_id",
    "parent_ids",
    "code_commit",
    "config_hash",
    "env_hash",
]


@dataclass
class ManifestRow:
    logical_id: str
    source_url: str
    doi: str
    version: str
    access_date: str
    licence: str
    bytes: int
    sha256: str
    drive_path: str
    drive_file_id: str = ""
    parent_ids: str = ""
    code_commit: str = ""
    config_hash: str = ""
    env_hash: str = ""


def sha256_file(path: Path | str, chunk_size: int = 8 * 1024 * 1024) -> str:
    """Compute hex SHA-256 digest of a file using streaming chunks."""
    digest = hashlib.sha256()
    with Path(path).open("rb") as f:
        for chunk in iter(lambda: f.read(chunk_size), b""):
            digest.update(chunk)
    return digest.hexdigest()


def ensure_manifest(manifest_path: Path | str) -> Path:
    """Ensure manifest CSV exists with exact v3 header columns."""
    p = Path(manifest_path)
    p.parent.mkdir(parents=True, exist_ok=True)
    if not p.exists():
        with p.open("w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(MANIFEST_COLUMNS)
    return p


def read_manifest(manifest_path: Path | str) -> List[dict]:
    """Read all rows from manifest.csv as dictionaries."""
    p = ensure_manifest(manifest_path)
    with p.open("r", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def append_manifest(
    manifest_path: Path | str,
    row: ManifestRow,
    allow_overwrite_logical_id: bool = False,
) -> None:
    """Append a provenance record. Never overwrites existing files/entries."""
    p = ensure_manifest(manifest_path)
    existing = read_manifest(p)
    if not allow_overwrite_logical_id:
        for r in existing:
            if r["logical_id"] == row.logical_id and r["sha256"] != row.sha256:
                raise ValueError(
                    f"Refusing to reuse logical_id '{row.logical_id}' for different "
                    f"content hash ({row.sha256[:12]} vs {r['sha256'][:12]}). "
                    "Assign a new logical_id per v3 Section 5."
                )
    data = asdict(row)
    with p.open("a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=MANIFEST_COLUMNS)
        writer.writerow(data)


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def verify_copy_hash(
    src_path: Path | str,
    dst_path: Path | str,
    expected_sha256: Optional[str] = None,
) -> str:
    """Verify source and copied destination have identical SHA-256 digests."""
    src_hash = sha256_file(src_path)
    if expected_sha256 is not None and src_hash != expected_sha256:
        raise ValueError(
            f"Source hash mismatch for {src_path}: got {src_hash}, expected {expected_sha256}"
        )
    dst_hash = sha256_file(dst_path)
    if src_hash != dst_hash:
        raise ValueError(
            f"Copy verification failed: src={src_hash} != dst={dst_hash} ({dst_path})"
        )
    return dst_hash
