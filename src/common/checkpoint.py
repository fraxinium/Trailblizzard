"""Atomic checkpointing with .done SHA-256 sidecars (v3 Section 4)."""

from __future__ import annotations

import pickle
import shutil
from pathlib import Path
from typing import Any, List, Optional

from .provenance import sha256_file


def done_marker(ckpt_path: Path) -> Path:
    return ckpt_path.with_suffix(ckpt_path.suffix + ".done")


def save_checkpoint_atomic(
    state: Any,
    local_dir: Path | str,
    drive_dir: Path | str,
    filename: str,
    keep_last: int = 3,
    best_name: Optional[str] = "best.ckpt",
    use_torch: bool = False,
) -> Path:
    """Write checkpoint locally, copy to Drive dir, then write .done SHA-256 file.

    Loaders must ignore any checkpoint without a matching .done sidecar.
    """
    local_dir_p = Path(local_dir)
    drive_dir_p = Path(drive_dir)
    local_dir_p.mkdir(parents=True, exist_ok=True)
    drive_dir_p.mkdir(parents=True, exist_ok=True)

    local_path = local_dir_p / filename
    tmp_local = local_dir_p / f"{filename}.tmp"

    if use_torch:
        import torch

        torch.save(state, tmp_local)
    else:
        with tmp_local.open("wb") as f:
            pickle.dump(state, f)

    tmp_local.replace(local_path)
    digest = sha256_file(local_path)

    dst_path = drive_dir_p / filename
    tmp_dst = drive_dir_p / f"{filename}.tmp"
    shutil.copy2(local_path, tmp_dst)
    tmp_dst.replace(dst_path)

    if sha256_file(dst_path) != digest:
        dst_path.unlink(missing_ok=True)
        raise IOError(f"Drive copy SHA-256 mismatch for {dst_path}")

    marker = done_marker(dst_path)
    marker.write_text(digest + "\n", encoding="utf-8")

    if keep_last > 0:
        prune_checkpoints(drive_dir_p, keep_last=keep_last, protect_names={best_name} if best_name else set())

    return dst_path


def is_checkpoint_valid(ckpt_path: Path | str) -> bool:
    """Return True only if checkpoint exists and matches its .done SHA-256 file."""
    p = Path(ckpt_path)
    m = done_marker(p)
    if not p.exists() or not m.exists():
        return False
    expected = m.read_text(encoding="utf-8").strip().split()[0]
    return sha256_file(p) == expected


def find_latest_valid_checkpoint(
    ckpt_dir: Path | str,
    exclude_names: Optional[set] = None,
) -> Optional[Path]:
    """Return most recently modified valid checkpoint (with matching .done)."""
    d = Path(ckpt_dir)
    if not d.exists():
        return None
    exclude = exclude_names or set()
    candidates: List[Path] = []
    for p in d.iterdir():
        if p.is_file() and not p.name.endswith((".done", ".tmp")) and p.name not in exclude:
            if is_checkpoint_valid(p):
                candidates.append(p)
    if not candidates:
        return None
    candidates.sort(key=lambda x: x.stat().st_mtime, reverse=True)
    return candidates[0]


def load_checkpoint_verified(ckpt_path: Path | str, use_torch: bool = False) -> Any:
    """Load checkpoint only after verifying its .done SHA-256 sidecar."""
    p = Path(ckpt_path)
    if not is_checkpoint_valid(p):
        raise ValueError(f"Checkpoint failed .done SHA-256 verification: {p}")
    if use_torch:
        import torch

        return torch.load(p, map_location="cpu", weights_only=False)
    with p.open("rb") as f:
        return pickle.load(f)


def prune_checkpoints(
    ckpt_dir: Path | str,
    keep_last: int = 3,
    protect_names: Optional[set] = None,
) -> List[Path]:
    """Keep the newest `keep_last` valid checkpoints plus any protected names."""
    d = Path(ckpt_dir)
    protect = protect_names or set()
    valid = [
        p
        for p in d.iterdir()
        if p.is_file() and not p.name.endswith((".done", ".tmp")) and p.name not in protect and is_checkpoint_valid(p)
    ]
    valid.sort(key=lambda x: x.stat().st_mtime, reverse=True)
    removed: List[Path] = []
    for old in valid[keep_last:]:
        done_marker(old).unlink(missing_ok=True)
        old.unlink(missing_ok=True)
        removed.append(old)
    return removed
