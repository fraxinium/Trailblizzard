"""Deterministic seeding helpers (v3 Section 4 / Gate G6)."""

from __future__ import annotations

import os
import random
from typing import Any, Dict

import numpy as np


def seed_everything(seed: int = 42, deterministic: bool = True) -> Dict[str, Any]:
    """Seed Python, NumPy, and PyTorch (if installed) deterministically."""
    os.environ["PYTHONHASHSEED"] = str(seed)
    if deterministic:
        os.environ.setdefault("CUBLAS_WORKSPACE_CONFIG", ":4096:8")

    random.seed(seed)
    np.random.seed(seed)

    info: Dict[str, Any] = {
        "seed": seed,
        "deterministic": deterministic,
        "cublas_workspace_config": os.environ.get("CUBLAS_WORKSPACE_CONFIG", ""),
        "torch_available": False,
    }

    try:
        import torch

        torch.manual_seed(seed)
        if torch.cuda.is_available():
            torch.cuda.manual_seed_all(seed)
        if deterministic:
            torch.use_deterministic_algorithms(True)
            if hasattr(torch.backends, "cudnn"):
                torch.backends.cudnn.deterministic = True
                torch.backends.cudnn.benchmark = False
        info.update(
            {
                "torch_available": True,
                "torch_version": torch.__version__,
                "cuda_available": torch.cuda.is_available(),
                "cuda_version": torch.version.cuda,
            }
        )
    except ImportError:
        pass

    return info
