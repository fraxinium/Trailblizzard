# Trailblizzard — Subglacial Lake `Rec1-2` Radar Case Study

A preregistered, reproducible physics-based radar test of active subglacial lake **`Rec1-2`** in **Recovery Glacier, East Antarctica** (`EPSG:3031`, `574.3 km²`; outline from [Feng et al., 2026](https://doi.org/10.5194/tc-20-2417-2026), Zenodo `18354195`).

- **Status (2026-12-31):** **`Rec1-2` case study complete (ready to freeze as `v1.0-rec1-2`).** Full results and caveats: **[REPORT.md](REPORT.md)** · **[PREREGISTRATION.md](PREREGISTRATION.md)** · **[CITATIONS.md](CITATIONS.md)** · **[NOTES.md](NOTES.md)**
- **Deferred work:** Autoencoder, 5-detector pipeline, and bulk downloads were intentionally **not started** because the basic physics calibration and placebo gates returned `not testable`.

---

## Why We Are Doing This

Satellite altimetry detects active subglacial lakes from surface height changes, but radar bed echoes over active lakes do not always look like classic bright "mirror" lakes (and can even appear *weaker*, as at Whillans; [Hills et al., 2024](https://doi.org/10.1029/2024GL109248)). After a Gate G0 coverage audit narrowed this project to **`Rec1-2`**, we set out to test one careful question **before** building any ML pipeline:

> *Using five seasons of legacy Operation IceBridge / CReSIS DC-8 radar (`2011–2012` at `9.5 MHz` BW; `2014, 2016, 2018` at `50 MHz` BW), is the bed echo inside `Rec1-2` measurably brighter or dimmer than thickness- and noise-matched surrounding ice—and does it pass calibration and placebo checks?*

Every finding is treated as a **candidate**, never a proven detection of water. Every test ends as **pass**, **fail**, or **not testable** (`not testable` is never a pass).

---

## What We Found

**Bottom line:** `Rec1-2` is brighter in all five seasons' point estimates (`+3.68` to `+6.02 dB`, with `2018` `null`), **but we cannot claim subglacial water or that `Rec1-2` stands out from ordinary non-lake bed.**

| Season (Band) | Gate G2 (within-season) | Matched `ΔP` (95% CI, `p`) | Placebo `N` (Separate*) | `\|Δ\| ≥ \|real\|` (Sep.*) | `p_abs` |
|---|---|---|---:|---:|---:|
| `2011 (9.5 MHz)` | `not testable` (`n=11`) | `+3.68 dB` `[+1.36, +6.06]`, `0.001` **`sig`** | `18` (`9`) | `4` (`3`) | `0.2632` |
| `2012 (9.5 MHz)` | `not testable` (`n=0`) | `+4.98 dB` `[+1.33, +8.10]`, `0.009` **`sig`** | `4` (`2`) | `1` (`1`) | `0.4000` |
| `2014 (50 MHz)` | `not testable` (`n=2`) | `+6.02 dB` `[+2.08, +9.97]`, `0.002` **`sig`** | `3` (`3`) | `0` (`0`) | `0.2500` |
| `2016 (50 MHz)` | `not testable` (`n=0`) | `+5.05 dB` `[+1.41, +7.78]`, `0.014` **`sig`** | `2` (`1`) | `0` (`0`) | `0.3333` |
| `2018 (50 MHz)` | `not testable` (`n=0`) | `+4.37 dB` `[−0.29, +8.85]`, `0.056` **`null`** | `4` (`2`) | `1` (`1`) | `0.4000` |

*\*Largest non-overlapping outline set chosen without looking at dB values. Required `N ≥ 19` per season; all 5 seasons are `not testable`.*

**Key takeaways:**
- **Outline gradient:** Shrinking/enlarging the `Rec1-2` outline shows `−2 km > 0 km > +2 km` in all 5/5 seasons.
- **Calibration (`G2`, `50 km` box):** Within-season crossovers are too sparse to test (`n < 30`). Between-season crossovers show large offsets (`+12.12 dB` `2012−2011`; `+4.31` to `+5.95 dB` involving `2018`; `n = 10–11`, `not testable`)—indicative of uncalibrated offsets, so cross-season power comparisons remain disallowed.
- **Placebo swing:** Ordinary non-lake bed extremes (`+7.52 dB` at `FAKE_017`, `−6.83 dB` at `FAKE_011`) are **as large as or larger than** `Rec1-2`'s signal (`+3.68` to `+6.02 dB`), showing brightness alone cannot discriminate. Note that `FAKE_017` sits across the **Shackleton Range** (Slessor flank) from `Rec1-2` (interior Recovery plain)—highlighting why shifted placebos can cross distinct bed regimes.
- **Positive control:** Re-running real `Rec1-2` through the placebo notebook (`15`) matched amended Task 7 (`13`) identically across all 5 seasons (`≤ 0.005 dB`). *(Verifies equivalence on the real lake only, not placebo-only choices.)*
- **On hold / skipped:** Valid matched injection test (skipped); Task 8 abruptness/slope/hydraulic potential (not started); Gate G1 artefact-flag gate (not formally closed).

See **[REPORT.md](REPORT.md)** for full tables, caveats (asymmetric unpicked dropout, control reuse, non-blind Task 5 labels), audit trail, and citations.

---

## Repo Layout

```text
trailblizzard/
  REPORT.md            # Final verified Rec1-2 case-study report
  PREREGISTRATION.md   # Frozen hypotheses, Task 4 plan, and dated amendments (a–l2)
  CITATIONS.md         # Verified papers, DOIs, and datasets
  NOTES.md             # Full lab log & Colab output records
  config/recovery.yaml
  env/{requirements-local.txt, colab-notes.md}
  notebooks/
    00_session_setup_and_resume_test.ipynb   # deterministic checkpoint/resume test
    01..03                                   # early Phase 0 (superseded AOI)
    04_gate_g0_lakes.ipynb .. 08_*.py        # Gate G0 lake-outline audit
    09_reproduce_rec1_2_g0.ipynb             # Task 2 reproduction (PASS)
    10_task3_threshold_window_sensitivity.ipynb  # Task 3 sensitivity (PASS)
    11_task5_pick_check_100.ipynb            # Task 5 100-trace hand-check (PASS)
    12_task6_rec1_2_height_series.ipynb      # Task 6 Zenodo 18354195 height series (PASS)
    13_task7_bed_strength.ipynb              # Amended Task 7 (no pooling, 2 km block bootstrap)
    14_gate_g2_crossovers.ipynb              # Gate G2 crossover check (50 km box)
    15_placebo_fake_lakes.ipynb              # Shifted fake-lake placebo test + pos. control
  results/                                   # Task 5 hand-check CSV, notes & comparison plot
  src/  tests/
```

## Environment

- Execution runs on **Google Colab CPU** with **`xopr==0.7.0`** (`oprdata`/`oprdata` public basic auth for `data.cresis.ku.edu`). See [env/colab-notes.md](env/colab-notes.md).
- Raw data and credentials are never committed to GitHub.
