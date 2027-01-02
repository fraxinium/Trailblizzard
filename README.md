# Trailblizzard ❄️

Umbrella research hub for preregistered, physics-based polar and cryosphere studies, covering Antarctic subglacial lakes and basal bed properties, and related questions across multiple data sources and methods.

Each investigation lives in its own isolated subfolder under **`studies/`** while sharing core helpers (`src/`), verified citations (`CITATIONS.md`), and environment setup (`env/`). Earlier studies focus on airborne radar over subglacial lakes, while future studies may use other instruments, datasets, and modeling approaches.

---

## Studies Index

| Study | Code Name | Region / Target | Status | Entry Doc |
|---|---|---|---|---|
| **`01_Trailblizz`** | **Trailblizz** | Recovery Glacier — subglacial lake `Rec1-2` | **Official Frozen (`v1.1-Trailblizz`)** — uncalibrated candidate (`+3.68` to `+6.02 dB`; `2018` `null`); G2 (within-season) & placebo `not testable`; no water claim | [REPORT.md](studies/01_Trailblizz/REPORT.md) |
| **`02_Defrost`** | **Defrost** | `FAKE_017` check & pipeline stress test | **Completed (`2027-01-02`, exploratory)** — `FAKE_017` as bright as `Rec1-2` with no published lake in checked outlines; `Rec1-2`/`FAKE_017`/`FAKE_011`/`FAKE_013` `inconclusive`, `FAKE_024` `collapsed`; no water claim | [REPORT.md](studies/02_Defrost/REPORT.md) |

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
    01_Trailblizz/           # Study #1: Trailblizz (official frozen v1.1-Trailblizz, read-only)
      REPORT.md
      PREREGISTRATION.md
      Auxiliary-Notebook.md
      config/
      notebooks/             # 00..15
      results/
    02_Defrost/              # Study #2: Defrost (completed 2027-01-02, exploratory)
      REPORT.md
      PREREGISTRATION.md
      RADARGRAM_CRITERIA.md
      Auxiliary-Notebook.md
      PLAN.md
      FIX_IT.md
      config/
      notebooks/             # 01..05
      results/               # grid maps, RG_*.png profiles, Rule 2 checks
```

*(Raw radar/altimetry data and credentials live in Google Drive / local gitignored paths and are never committed to GitHub.)*

---

## Core Standards (All Studies)

1. **Preregister before running strength tests.** Any post-hoc change is logged with a dated amendment.
2. **Strict verdicts:** every test ends as **`pass`**, **`fail`**, or **`not testable`** (`not testable` is never a pass).
3. **Every anomaly is a candidate**, never a discovery — no single proxy (e.g., radar brightness alone) is enough to claim a physical mechanism.
4. **Heavy ML/detectors stay deferred** until at least one study passes calibration (G2) and placebo checks.
5. **Environment:** Study-specific dependencies live inside each study or `env/` (e.g., radar studies currently use Colab CPU with **`xopr==0.7.0`** and `oprdata`/`oprdata` public basic auth for `data.cresis.ku.edu`). See [env/colab-notes.md](env/colab-notes.md).

---

## License & Citation

- **Code & notebooks:** [MIT License](LICENSE)
- **Reports, docs, notes & figures:** [CC BY 4.0](LICENSE-DOCS)
- **How to cite:** See [CITATION.cff](CITATION.cff) (or click **Cite this repository** on GitHub)

