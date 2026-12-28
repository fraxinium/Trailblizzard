"""Unit tests for v3 core provenance, checkpoint, precision, and reproducibility utils."""

from __future__ import annotations

import os
import random
import sys
import time
from pathlib import Path

import numpy as np
import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from src.common.checkpoint import (
    done_marker,
    find_latest_valid_checkpoint,
    is_checkpoint_valid,
    load_checkpoint_verified,
    save_checkpoint_atomic,
)
from src.common.drive_layout import DRIVE_SUBDIRS, ensure_drive_layout
from src.common.precision import normalized_db_to_float16
from src.common.provenance import (
    MANIFEST_COLUMNS,
    ManifestRow,
    append_manifest,
    read_manifest,
    sha256_file,
    utc_now_iso,
    verify_copy_hash,
)
from src.common.reproducibility import seed_everything


def test_manifest_schema_and_no_silent_overwrite(tmp_path: Path) -> None:
    manifest = tmp_path / "manifest.csv"
    row = ManifestRow(
        logical_id="opr_test_frame_1",
        source_url="https://example.org/frame1.mat",
        doi="10.0000/test",
        version="v1",
        access_date=utc_now_iso(),
        licence="CC-BY-4.0",
        bytes=123,
        sha256="a" * 64,
        drive_path="/MyDrive/polar/raw/opr/frame1.mat",
    )
    append_manifest(manifest, row)
    rows = read_manifest(manifest)
    assert len(rows) == 1
    assert list(rows[0].keys()) == MANIFEST_COLUMNS

    # Different hash for same logical_id must raise
    bad_row = ManifestRow(**{**row.__dict__, "sha256": "b" * 64})
    with pytest.raises(ValueError, match="Refusing to reuse logical_id"):
        append_manifest(manifest, bad_row)


def test_sha256_and_verify_copy(tmp_path: Path) -> None:
    src = tmp_path / "src.bin"
    dst = tmp_path / "dst.bin"
    src.write_bytes(b"recovery-glacier-radar-payload")
    dst.write_bytes(b"recovery-glacier-radar-payload")

    digest = verify_copy_hash(src, dst, expected_sha256=sha256_file(src))
    assert len(digest) == 64

    dst.write_bytes(b"corrupted")
    with pytest.raises(ValueError, match="Copy verification failed"):
        verify_copy_hash(src, dst)


def test_atomic_checkpoint_done_marker_and_pruning(tmp_path: Path) -> None:
    local_dir = tmp_path / "local"
    drive_dir = tmp_path / "drive"

    paths = []
    for i in range(5):
        p = save_checkpoint_atomic(
            state={"step": i, "loss": float(1.0 / (i + 1))},
            local_dir=local_dir,
            drive_dir=drive_dir,
            filename=f"step_{i:02d}.ckpt",
            keep_last=3,
            best_name="best.ckpt",
            use_torch=False,
        )
        paths.append(p)
        time.sleep(0.02)

    # Only last 3 checkpoints retained
    remaining = sorted(
        p.name for p in drive_dir.iterdir() if p.is_file() and not p.name.endswith(".done")
    )
    assert remaining == ["step_02.ckpt", "step_03.ckpt", "step_04.ckpt"]

    latest = find_latest_valid_checkpoint(drive_dir)
    assert latest is not None and latest.name == "step_04.ckpt"
    loaded = load_checkpoint_verified(latest, use_torch=False)
    assert loaded["step"] == 4

    # Corrupting checkpoint must invalidate it
    latest.write_bytes(b"tampered")
    assert not is_checkpoint_valid(latest)
    assert done_marker(latest).exists()
    with pytest.raises(ValueError, match="failed .done SHA-256 verification"):
        load_checkpoint_verified(latest, use_torch=False)


def test_float16_roundtrip_check() -> None:
    rng = np.random.default_rng(42)
    norm_db = rng.uniform(-3.0, 3.0, size=(128, 128)).astype(np.float32)
    norm_db[0, 0] = np.nan
    out = normalized_db_to_float16(norm_db, scale_db=10.0, max_error_db=0.05)
    assert out.dtype == np.float16
    assert np.isnan(out[0, 0])

    # Unreasonably large scale must fail < 0.05 dB check
    with pytest.raises(ValueError, match="round-trip error"):
        normalized_db_to_float16(np.array([100.5], dtype=np.float32), scale_db=1.0, max_error_db=0.05)


def test_seed_everything_determinism() -> None:
    info1 = seed_everything(42, deterministic=True)
    r1 = random.random()
    n1 = np.random.rand(4)
    assert os.environ.get("CUBLAS_WORKSPACE_CONFIG") == ":4096:8"
    assert info1["seed"] == 42

    seed_everything(42, deterministic=True)
    r2 = random.random()
    n2 = np.random.rand(4)
    assert r1 == r2
    assert np.array_equal(n1, n2)


def test_ensure_drive_layout(tmp_path: Path) -> None:
    layout = ensure_drive_layout(tmp_path / "polar", run_id="phase0_audit")
    for sub in DRIVE_SUBDIRS:
        assert (tmp_path / "polar" / sub).is_dir()
    assert layout["outputs_run"].is_dir()
