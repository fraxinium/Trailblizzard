# Trailblizzard — Status Summary for Claude

**Date:** 2026-12-30  
**Repo:** `https://github.com/fraxinium/Trailblizzard` (`main`, HEAD prior to this file: `151f5eb`)  
**Scope:** Gate G0 Conditional Go — case study of **`Rec1-2`** (Recovery Glacier, East Antarctica, `574.3 km²`, `EPSG:3031`). Autoencoder, 5-detector pipeline, and bulk downloads remain **deferred**.  
**Rule:** Every finding is a **candidate**, never a discovery. Every test ends as **pass**, **fail**, or **not testable** (`not testable` is never a pass).

---

## 1. What Was Done Since Your Last Review

All fixes you requested in `PREREGISTRATION.md` were committed **before** running the corresponding notebooks, and then executed in Colab CPU (`xopr==0.7.0`, `ds.Data` linear `float32`):

| Step | Commit | Status |
| --- | --- | --- |
| Post-Task-7 amendment `(a–e)` | `9aa8133` | Committed before re-run |
| Pre-rerun addendum `(f–k)` | `654b27e` | Committed before re-run |
| Gate G2 rules `(l)`, `(l1)`, `(l2)` + control decision | `567790e` | Committed before G2 |
| Revised `(l1)` (per-flight) + hardened `14_gate_g2_crossovers.ipynb` | `a58e3a7` | Fixed chord bug, self-tests via real verdict functions, unpicked tracking, missing-bed-elev guard, acute angles |
| Gate G2 box widened `10 km → 50 km` in `PREREGISTRATION.md` & `14` | `7c66191` | Committed before `50 km` run |
| Gate G2 `50 km` run logged in `NOTES.md` | `e610dc1` | **All 5 seasons `not testable` within-season** |
| Amended `13_task7_bed_strength.ipynb` (rules `a–e`, `f–k`, `l–l2`) | `1df2415` | Committed before re-run |
| Amended Task 7 run logged in `NOTES.md` | `43000d8` | **4 seasons `sig`, `2018` flipped to `null`** |
| **Fake-lake placebo test** (`15_placebo_fake_lakes.ipynb`) | `151f5eb` | **Written, NOT yet run** |

---

## 2. Gate G2 (`50 km` Box) Results

`94` frames, `11` flights, `180,099` traces (`36,195` unpicked = `20.1%`), `0` failed.  
**Vertical datum confirmed identical across all 5 seasons (`2011, 2012, 2014, 2016, 2018`):** `units='m'`, `height_above_reference_ellipsoid` (WGS84).  
Same-band intersections on contiguous `500 m` segments: `155` total (`38` excluded inside `Rec1-2 + 2 km`, `117` kept outside).

- **Within-season (`100 m` primary):** ALL 5 seasons **`not testable`** (`n < 30`), so **no pooling** under rule `(l2)`:
  - `2011 (9.5 MHz)`: `n_total=15`, `n_both_det=11`, `n_one_sided=1`, `n_lost_unpicked=3`, `med_angle=50.6°`, `med_signed=-0.64 dB`, `med_abs=1.98 dB`, `med_abs_bed=14.1 m` → `not testable` (`l1_flight_fail=False`).
  - `2014 (50 MHz)`: `n_total=2`, `n_both_det=2`, `med_angle=56.8°`, `med_signed=+0.42 dB`, `med_abs=0.66 dB`, `med_abs_bed=5.1 m` → `not testable`.
  - `2012`, `2016`, `2018`: `0` intersections → `not testable`.
  - Revised `(l1)` per-flight: all flights `not testable` (`n=1–7`). Note `Data_20111020_02` was `-5.08 dB` on `n=2`.
- **Between-season (`100 m` primary — major calibration finding):**
  - `50 MHz: 2016 − 2014`: `n_both_det=32`, `med_signed=+2.25 dB`, `med_abs=2.47 dB`, `med_abs_bed=6.0 m` → **`pass`** *(caveat: `med_angle=0.7°`, mostly nearly parallel repeat tracks)*.
  - `50 MHz: 2018 − 2014`: `n_both_det=11`, `med_angle=61.6°`, **`+5.95 dB`**, `14.3 m` → `not testable`.
  - `50 MHz: 2018 − 2016`: `n_both_det=10`, `med_angle=50.8°`, **`+4.31 dB`**, `16.9 m` → `not testable`.
  - **`9.5 MHz: 2012 − 2011`:** `n_both_det=11`, `med_angle=54.2°`, **`+12.12 dB`**, `23.7 m` → `not testable`.

*(Takeaway: Cross-season power offsets are as big as or bigger than Task 7's signal despite bed picks agreeing within `~6–24 m`. Cross-season power comparison is strictly forbidden.)*

---

## 3. Amended Task 7 Results (`13_task7_bed_strength.ipynb`, Commit `1df2415`)

- Strictly within-season matching (`assert (m_in['year'] == m_out['year']).all()`), matching on `(h_ice_m, surf_noise_db)` only.
- Independent two-sided `2 km` block bootstrap (`B = 2000`, weighted by product of inside & outside block counts). Self-test passed (`constant diff=4.0 → obs=CI=4.0 dB`).
- **No pooled rows** (rule `l2`). Invalid unmatched injection test removed (rule `d`).
- `36` frames, `46,527` total traces in `10 km` box, `0` failed.

### Primary Comparison (`0 km`, `GAP=2.0 µs`, `THR=6 dB`, `N_a=12 dB/km`, `keep_all_controls`)

| Season | Band | G2 Status | n_matched | uniq_out | max_reuse | cens in/out | Δ (dB) | 95% CI | med Δ | det-only | p (2-sided) | Verdict |
| --- | --- | --- | ---: | ---: | ---: | --- | ---: | --- | ---: | ---: | ---: | --- |
| 2011 | 9.5 MHz | not testable (n=11) | 3,097 | 1,252 | 28 | 38.3% / 51.1% | +3.68 | [+1.36, +6.06] | +1.94 | +3.79 | 0.001 | **sig** |
| 2012 | 9.5 MHz | not testable (n=0) | 1,713 | 471 | 73 | 21.3% / 32.7% | +4.98 | [+1.33, +8.10] | +4.46 | +6.21 | 0.009 | **sig** |
| 2014 | 50 MHz | not testable (n=2) | 4,908 | 1,431 | 69 | 5.3% / 3.9% | +6.02 | [+2.08, +9.97] | +5.60 | +6.52 | 0.002 | **sig** |
| 2016 | 50 MHz | not testable (n=0) | 3,345 | 728 | 193 | 11.4% / 16.3% | +5.05 | [+1.41, +7.78] | +5.37 | +5.54 | 0.014 | **sig** |
| **2018** | **50 MHz** | **not testable (n=0)** | 5,231 | 1,074 | 109 | 9.5% / 6.7% | **+4.37** | **[−0.29, +8.85]** | +4.10 | +4.71 | **0.056** | **null** |

### Supporting Diagnostics
- **Other-lake controls (`10 km` box, addendum `i`):** `69 / 20,767` (`0.33%`), all in `2011 Rec1-1`. Excluding them changes `2011` by `−0.01 dB` (`+3.67 dB`) and all other seasons by `0.00 dB`.
- **Unpicked traces dropped (amendment `b`):** **strongly asymmetric** — much higher outside than inside:
  - `2011`: out `20.2%` (`1,150/5,692`) vs in `8.3%` (`281/3,378`)
  - `2012`: out `30.3%` (`949/3,136`) vs in `1.1%` (`19/1,732`)
  - `2014`: out `17.6%` (`1,432/8,132`) vs in `0.4%` (`22/4,930`)
  - `2016`: out `27.1%` (`1,575/5,805`) vs in `2.4%` (`81/3,426`)
  - `2018`: out `33.8%` (`1,588/4,696`) vs in `5.8%` (`325/5,600`)
- **Thresholds (`THR = 3 / 6 / 10 dB`):** verdicts unchanged (`2011, 2012, 2014, 2016` all `sig`; `2018` `null` at all three: `p = 0.088 / 0.074 / 0.076`).
- **Outline gradient (`−2 km > 0 km > +2 km`) in ALL 5/5 seasons:**
  - `2011`: `+7.49 (sig) → +3.68 (sig) → +2.82 (sig)`
  - `2012`: `+7.13 (sig) → +4.98 (sig) → +1.25 (null, p=0.488)`
  - `2014`: `+7.57 (sig) → +6.02 (sig) → +5.05 (sig)`
  - `2016`: `+6.60 (sig) → +5.05 (sig) → +2.64 (null, p=0.268)`
  - `2018`: `+5.80 (sig, p=0.006) → +4.37 (null) → +3.88 (null, p=0.209)`
- **Other sensitivities** (`N_a ∈ {8, 16}`, `GAP=3.0 µs`, `−6 dB` censoring penalty, excl. Task 5 flagged frames): no verdict changes (`2014` excl. flagged: `+7.65 dB sig`; `2018` excl. flagged: `+4.05 dB null`).

---

## 4. What Is Next (and Open Items)

1. **Fake-lake placebo test (`notebooks/15_placebo_fake_lakes.ipynb`, commit `151f5eb`) — written, not yet run.**
   - Shifts `Rec1-2` outline onto a fixed `25 km` grid across `[-100, +100] km` (`RNG_SEED=20261230`), rejecting any polygon touching any real lake `+ 2 km`.
   - Uses identical Task 7 constants, strictly within-season, requires `n_in_fake ≥ 0.5 × n_in_real`.
   - Scores `p_placebo_abs = (1 + #{|Δ_fake| ≥ |Δ_real|}) / (1 + N_qual)` (needs `N_qual ≥ 19` per season; otherwise `not testable`).
   - **Review ask for Claude:** before/as we run it, sanity-check `15_placebo_fake_lakes.ipynb` for any flaw (e.g., overlapping fake polygons on a `25 km` grid making placebos spatially correlated, or whether `25 km` step leaves too few independent samples vs `≥ 19`).
2. **Valid matched injection test** (in placebo areas, inject `0, ±3, ±6, ±9 dB` **before** detection) — still owed for the smallest detectable difference.
3. **Other open items:**
   - `2009–2010` frame check table (addendum `i`) was not pasted in the `50 km` G2 output.
   - Gate G1 QA not formally closed.
   - Literature check on **Humbert 2018** and **Fricker 2014** (radar images over Rec1).
   - Task 8 (abruptness, roll/surface power, bed slope, hydraulic potential) **waits** until `Rec1-2` passes placebo.
   - Notebooks `13` and `14` currently hold results logged in `NOTES.md` (saved Colab outputs not yet committed into the `.ipynb` files themselves).
   - Untracked file left untouched: `results/task5_handcheck_comparison.png`.
