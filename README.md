# Trailblizzard — Polar Radar Discovery Pipeline (v3 Hybrid)

Reproducible, hypothesis-driven multi-sensor discovery pipeline targeting **Recovery Glacier, East Antarctica** (fallback: David Glacier).

- **Governing docs:** [PREREGISTRATION.md](PREREGISTRATION.md) · [CITATIONS.md](CITATIONS.md) · [manifest.csv](manifest.csv)
- **Hybrid compute split:**
  - **Laptop (this repo):** Code, unit tests, git history, manifest, viewing outputs (target `< 5 GB`).
  - **Colab CPU:** STAC audit, downloads straight to Drive, QA, physics features, shard packing.
  - **Colab T4 (16 GB):** Masked autoencoder training and embedding extraction.
  - **Google Drive (`/MyDrive/trailblizzard/`):** Immutable raw archives, `.zarr.zip`, `.tar` shards, atomic checkpoints, outputs.

## Repo Layout

```text
trailblizzard/
  PREREGISTRATION.md   CITATIONS.md   manifest.csv   README.md   NOTES.md
  config/recovery.yaml
  env/{requirements-local.txt, colab-notes.md}
  notebooks/
    00_session_setup_and_resume_test.ipynb
    01_phase0_audit.ipynb
  src/
    common/{provenance.py, reproducibility.py, checkpoint.py, precision.py, drive_layout.py}
    {ingest,qa,physics,detectors,ml,validate,report}/
  tests/
    test_core_utils.py
```

## Quick Start

1. Push this repo to a **private** GitHub repository (data and secrets are git-ignored).
2. On **Google Colab**, open `notebooks/00_session_setup_and_resume_test.ipynb` to mount Drive, create `/MyDrive/trailblizzard/` folders, save `env/colab.lock`, and pass the kill/resume determinism test.
3. Run `notebooks/01_phase0_audit.ipynb` on **Colab CPU** (metadata-only first!) to produce `inventory.csv`, the Recovery coverage map, measured download sizes, and the **Gate G0** go/no-go note. Stop and review before bulk downloads.

## Local Tests

```bash
pytest -q
```
