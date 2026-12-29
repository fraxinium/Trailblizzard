# Trailblizzard — Polar Radar Discovery Pipeline (v3 Hybrid)

Reproducible, hypothesis-driven multi-sensor pipeline targeting **Recovery Glacier, East Antarctica**.

- **Current status (2026-12-29):** **Gate G0 Conditional Go** — scope narrowed to a physics-based case study of subglacial lake **`Rec1-2`** (`Rec2` set aside, `RecN2` supporting only). Autoencoder, 5-detector pipeline, and bulk downloads are **deferred** pending the `Rec1-2` bed-echo strength comparison.
- **Governing docs:** [PREREGISTRATION.md](PREREGISTRATION.md) · [CITATIONS.md](CITATIONS.md) · [NOTES.md](NOTES.md) · [manifest.csv](manifest.csv)
- **Active environment note:** `xopr==0.7.0` on Colab CPU (`oprdata`/`oprdata` public basic auth for `data.cresis.ku.edu`). See [env/colab-notes.md](env/colab-notes.md).
- **Hybrid compute split:**
  - **Laptop (this repo):** Code, unit tests, git history, manifest, viewing outputs (target `< 5 GB`; no local Python installed).
  - **Colab CPU:** STAC audit, downloads straight to Drive, QA, physics features, shard packing.
  - **Colab T4 (16 GB):** *Deferred* — masked autoencoder training only if justified by physics results.
  - **Google Drive (`/MyDrive/trailblizzard/`):** Immutable raw archives, `.zarr.zip`, `.tar` shards, atomic checkpoints, outputs.

## Repo Layout

```text
trailblizzard/
  PREREGISTRATION.md   CITATIONS.md   manifest.csv   README.md   NOTES.md
  config/recovery.yaml
  env/{requirements-local.txt, colab-notes.md}
  notebooks/
    00_session_setup_and_resume_test.ipynb   # passed deterministic kill/resume test
    01_phase0_audit.ipynb .. 03_gate_g0_complete.ipynb   # early Phase 0 (superseded AOI)
    04_gate_g0_lakes.ipynb .. 08_is_the_echo_real.py     # lake-outline audit (originals)
    09_reproduce_rec1_2_g0.ipynb             # standalone Task 2 reproduction notebook
  src/
    common/{provenance.py, reproducibility.py, checkpoint.py, precision.py, drive_layout.py}
    {ingest,qa,physics,detectors,ml,validate,report}/
  tests/
    test_core_utils.py
```

## Quick Start

1. Push this repo to the **private** GitHub repository (data and secrets are git-ignored).
2. On **Google Colab CPU**, run `notebooks/09_reproduce_rec1_2_g0.ipynb` (**Runtime > Run all**) to reproduce the `Rec1-2` echo-presence table from a fresh session and write `env/colab.lock`.
3. Do **not** run bulk downloads, autoencoders, or detector sweeps until the `Rec1-2` physics analysis plan in [PREREGISTRATION.md](PREREGISTRATION.md) is approved.

## Local Tests

```bash
pytest -q
```
