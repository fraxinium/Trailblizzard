# Trailblizzard

Umbrella research hub for preregistered, physics-based polar and cryosphere studies, covering Antarctic subglacial lakes and basal bed properties, and related questions across multiple data sources and methods.

Each investigation lives in its own isolated subfolder under **`studies/`** while sharing core helpers (`src/`), verified citations (`CITATIONS.md`), and environment setup (`env/`). Earlier studies focus on airborne radar over subglacial lakes, while future studies may use other instruments, datasets, and modeling approaches.

---

## Studies Index

| Study | Region / Target | Status | Entry Doc |
|---|---|---|---|
| **[`01_rec1-2`](studies/01_rec1-2/)** | Recovery Glacier — subglacial lake `Rec1-2` | **Frozen (`v1.0-rec1-2`)** — uncalibrated candidate (`+3.68` to `+6.02 dB`; `2018` `null`); G2 & placebo `not testable`; no water claim | [REPORT.md](studies/01_rec1-2/REPORT.md) |
| **[`02_fake017_check`](studies/02_fake017_check/)** | Shackleton Range / Slessor flank (`FAKE_017`) | **Planned (Track A)** — cheap GIS overlap check vs. published lake shapefiles (no new downloads) | [README.md](studies/02_fake017_check/README.md) |
| **[`03_multilake_screen`](studies/03_multilake_screen/)** | Multi-lake coverage screen & next site | **Planned (Track B)** — screen reachable G2 (`n ≥ 30`) & placebo (`N ≥ 19`) *before* any strength run | [README.md](studies/03_multilake_screen/README.md) |

---

## Shared Hub Layout

```text
Trailblizzard/
  README.md                  # Hub index (this file)
  CITATIONS.md               # Shared verified literature & dataset DOIs
  manifest.csv               # Shared provenance manifest
  env/                       # Colab & local environment notes (xopr==0.7.0)
  src/                       # Reusable radar, GIS, provenance & stats helpers
  tests/                     # Core unit tests
  studies/
    01_rec1-2/               # Frozen v1.0-rec1-2 case study (read-only)
      REPORT.md
      PREREGISTRATION.md
      NOTES.md
      config/
      notebooks/             # 00..15
      results/
```

*(Raw radar/altimetry data and credentials live in Google Drive / local gitignored paths and are never committed to GitHub.)*

---

## Core Standards (All Studies)

1. **Preregister before running strength tests.** Any post-hoc change is logged with a dated amendment.
2. **Strict verdicts:** every test ends as **`pass`**, **`fail`**, or **`not testable`** (`not testable` is never a pass).
3. **Every anomaly is a candidate**, never a discovery as no single proxy (e.g., radar brightness alone) is enough to claim a physical mechanism.
4. **Heavy ML/detectors stay deferred** until at least one study passes calibration (G2) and placebo checks.
5. **Environment:** Study-specific dependencies live inside each study or `env/` (e.g., radar studies currently use Colab CPU with **`xopr==0.7.0`** and `oprdata`/`oprdata` public basic auth for `data.cresis.ku.edu`). See [env/colab-notes.md](env/colab-notes.md).
