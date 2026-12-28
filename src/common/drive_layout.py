"""Google Drive archive layout helper (v3 Section 2)."""

from __future__ import annotations

from pathlib import Path
from typing import Dict

DRIVE_SUBDIRS = [
    "raw",
    "features",
    "shards",
    "checkpoints",
    "outputs",
    "manifests",
    "env",
]


def ensure_drive_layout(drive_root: Path | str, run_id: str | None = None) -> Dict[str, Path]:
    """Create standard /MyDrive/trailblizzard/ directory hierarchy."""
    root = Path(drive_root)
    paths: Dict[str, Path] = {"root": root}
    for sub in DRIVE_SUBDIRS:
        p = root / sub
        p.mkdir(parents=True, exist_ok=True)
        paths[sub] = p
    if run_id:
        for sub in ("features", "shards", "checkpoints", "outputs"):
            rp = root / sub / run_id
            rp.mkdir(parents=True, exist_ok=True)
            paths[f"{sub}_run"] = rp
    return paths
