"""Precision safeguards for radar patch storage (v3 Section 3)."""

from __future__ import annotations

import numpy as np


def normalized_db_to_float16(
    arr_db_norm: np.ndarray,
    scale_db: float = 1.0,
    max_error_db: float = 0.05,
) -> np.ndarray:
    """Convert *already dB-converted and normalized* radar arrays to float16.

    Linear echo power can underflow float16; callers must convert to dB and
    normalize first. Verifies that finite-value round-trip error stays below
    `max_error_db` (scaled back by `scale_db`).
    """
    arr = np.asarray(arr_db_norm, dtype=np.float32)
    arr_f16 = arr.astype(np.float16)
    finite = np.isfinite(arr)
    if np.any(finite):
        roundtrip_err_db = float(np.max(np.abs(arr_f16[finite].astype(np.float32) - arr[finite])) * scale_db)
        if roundtrip_err_db >= max_error_db:
            raise ValueError(
                f"float16 round-trip error {roundtrip_err_db:.4f} dB >= limit {max_error_db} dB. "
                "Confirm array is dB-converted and normalized (not linear power)."
            )
    return arr_f16
