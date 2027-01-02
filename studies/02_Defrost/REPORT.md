# `02_Defrost` — Final Study Report

**Status:** **Completed (Exploratory Follow-Up)**  
**Baseline:** `01_Trailblizz` ([`v1.1-Trailblizz`](../01_Trailblizz/REPORT.md), commit `9a9209f`, read-only)  
**Preregistration:** [PREREGISTRATION.md](PREREGISTRATION.md) (`f838f19`, Amendments A1 & A2 `ef69aeb`, Amendment A3 `b7ffd3c`)  
**Exploratory Radargram Criteria:** [RADARGRAM_CRITERIA.md](RADARGRAM_CRITERIA.md) (`6c62e2b`, pre-run note `3837abb`)  
**Date:** `2027-01-02`

> **Bottom line (method and limits):** No target is `still bright` under the preregistered rules, and **`FAKE_017` (with no published lake in the checked inventories) produces same-flight bed-echo brightness as large as or larger than `Rec1-2`**. Same-flight brightness alone therefore does **not** identify a subglacial lake. This study does **not** test for or claim subglacial water, and it does **not** select a next target study yet (the matched injection test and coverage screen have not been run yet).

---

## 1. Provenance & Timestamps

| Event | Commit | Timestamp (`+05:30`) |
| --- | --- | --- |
| Official frozen baseline `v1.1-Trailblizz` | `9a9209f` | Prior frozen release (read-only) |
| Initial `PREREGISTRATION.md` frozen | `f838f19` | `2027-01-01 22:07:30` |
| **Amendments A1 & A2 + NSIDC-0484 v2 velocity table** | **`ef69aeb`** | **`2027-01-02 17:20:35`** *(before any Stage 2 brightness was read)* |
| First Stage 2 attempt (`load_frame` API error; no brightness read) | — | `2027-01-02 17:29:49` |
| First **A2 (primary)** Stage 2 results produced | `4b18c4a` | `2027-01-02 ~17:43–17:49` *(exact cell start time unknown)* |
| **A3 (secondary)** post-hoc correction + `RecN11–14` Rule 2 check | `b7ffd3c` | `2027-01-02 20:59:13` |
| **`RADARGRAM_CRITERIA.md`** committed (before viewing `02_Defrost` radargrams) | `6c62e2b` | `2027-01-02` *(prior to `05_` run)* |
| Fixed `05_radargram_inspection.ipynb` + pre-run criteria note | `3837abb` | `2027-01-02` *(prior to `05_` run)* |
| `05_radargram_inspection.ipynb` executed (`05_DF_output.zip`) | — | `2027-01-02 21:41:42` (`16:11:42 UTC`) |

- **Primary vs. secondary:** **A2 (`03_stage2_defrost_tests.ipynb`) is primary.** **A3 (`04_stage2_defrost_tests_a3.ipynb`) is secondary** and was added **after** A2 results were seen to match Study #1's pooled z-score matching and two-sided independent 2 km block bootstrap.
- **Hand-worked vs. automated verdicts:** A2 verdicts were worked out by hand; the automated Rules 1–6 evaluator ran only for A3.
- **Notebook separation:** `03_stage2_defrost_tests.ipynb` (A2) and `04_stage2_defrost_tests_a3.ipynb` (A3) are stored as separate files with separate Drive output folders (`stage2_tests/` vs `stage2_tests_a3/`).

---

## 2. Targets, Ice-Flow Velocities & Rule 2 Outlines

All five targets share the `574.30 km²` `Rec1-2` polygon (`lake outlines__Rec1-2.csv`, `EPSG:3031`) shifted across the Recovery–Slessor region. Ice-flow azimuths (`grid_az_deg`, clockwise from `+y` / grid north in `EPSG:3031`) come from **NSIDC-0484 v2 (`450 m`, `1995–2016`)** ([02_velocity_azimuth_lookup.ipynb](notebooks/02_velocity_azimuth_lookup.ipynb), [01_stage1_map_check.md](results/01_stage1_map_check.md)). All five pass `σ_θ ≤ 22.5°` (no compass fallback needed).

| Target | Shift (`EPSG:3031`) | Centroid (`WGS84`) | Speed (`m/yr`) | Grid Azimuth | `σ_θ` | Status |
| --- | --- | --- | ---: | ---: | ---: | --- |
| **`Rec1-2`** | `(0, 0)` | `−81.19487°, −28.25321°` | `257.65` | `229.0°` | `±0.3°` | `reliable` |
| **`FAKE_017`** | `(−75, +100 km)` | `−80.06321°, −29.24473°` | `438.41` | `220.1°` | `±0.2°` | `reliable` |
| **`FAKE_011`** | `(−75, −75 km)` | `−81.42388°, −34.49959°` | `487.36` | `259.2°` | `±0.1°` | `reliable` |
| **`FAKE_013`** | `(−75, 0 km)` | `−80.84997°, −32.05565°` | `114.68` | `305.8°` | `±0.6°` | `reliable` |
| **`FAKE_024`** | `(−50, +100 km)` | `−80.17279°, −28.07689°` | `10.41` | `326.3°` | `±13.9°` | `reliable` |

### Rule 2 (Known Lake Outline Check)

> **Summary:** **No trigger from the Wilson 2025 and Feng 2026 outlines; Livingstone 2022 is `not testable` (points only).**

- **Wilson 2025 (`156/156` outlines: `121` new + `35` existing):** `0` overlaps with any target (`0` `Slessor_*` outlines exist in this dataset). Nearest centroids include `Recovery_68` (`109.7 km` S of `FAKE_017`, `41.7 km` of `Rec1-2`, `34.7 km` of `FAKE_013`) and `Recovery_50` (`33.9 km` of `FAKE_013`, `43.0 km` of `FAKE_011`).
- **Feng 2026 (`RecN1–14` — all `14/14` checked):** `RecN1–10` checked inside `04_stage2_defrost_tests_a3.ipynb` (`0` overlaps); `RecN11–14` were excluded by Study #1's `< 600 km` distance filter and checked directly from Zenodo `18354195` ([02_recn11_14_rule2_check.md](results/02_recn11_14_rule2_check.md)): all four lie **`687.8–1,064.2 km`** away from every target.
- **Livingstone 2022 (`773` points, no polygons):** `not testable` under the `25%` polygon overlap rule (`Slessor1` is `76.4 km E` of `FAKE_017` and `55.3 km E` of `FAKE_024`; `Recovery1` and `Recovery2` lie near/inside `Rec1-2`).
- **`Rec1-2` self-exclusion judgement call:** Excluding `Rec1-2`'s own Feng 2026 outline from Rule 2 was a **judgement call** (Rule 2 names `RecN1–14`, and self-overlap fails the enrichment test `100% > 100%`). `Rec1-2` remains a published subglacial lake as background context, not as a Rule 2 trigger.

---

## 3. Stage 2 Verdicts (A2 Primary & A3 Secondary)

All five verdicts are **identical** under A2 (primary, worked out by hand) and A3 (secondary, automated).

| Target | Verdict (A2 & A3) | Deciding Reason |
| --- | --- | --- |
| **`Rec1-2`** | **`inconclusive`** | A2: all tested `2011` and `2018` flights `> 0 dB` (incl. `20111020` at `+0.685 [+0.097, +1.460]`, `64.7%/87.3%` censored), **but** `2011` `along_down` crosses `0` (`[−0.717, +4.930]`). A3: `20111107` (`[−0.631, +7.022]`) and `20181018` (`[−0.139, +8.532]`) also cross `0`. |
| **`FAKE_017`** | **`inconclusive`** | Bright on `20111030` (`+6.68` A2 / `+6.59` A3) and `20181010` (`+7.82` A2 / `+7.79` A3), **but** `20111021` spans `0`, `2011` `along_down` fails, and Rule 4 difference CIs include `0`. Under A3, `20181010` also crosses `0` (`[−1.245, +15.287]`). |
| **`FAKE_011`** | **`inconclusive`** | Dim in `2011`, wide CI spanning `0` in `2018` (`[−10.54, +6.10]` A2 / `[−12.59, +7.02]` A3). |
| **`FAKE_013`** | **`inconclusive`** | Bright in `2011` (`+5.55`), flat in `2018` (`−0.05` A2 / `−0.40` A3). |
| **`FAKE_024`** | **`collapsed`** | Consistently dimmer (`−5.88` / `−3.34` A2; `−6.13` / `−3.36` A3); entire 95% CI `< 3.0 dB` (and `< 0 dB`) in both `2011` and `2018`. **Only `1` testable flight/year → flight consistency is `not testable`.** |

### Key Same-Flight Contrasts (`FAKE_017` & `Rec1-2`, A3 Secondary Verified in `05_`)

| Target | Flight | `n_matched` | Blocks (`in`/`out`) | A3 `Δ` (`dB`) | A3 95% CI (`dB`) |
| --- | --- | ---: | ---: | ---: | --- |
| `FAKE_017` | `20111021` | `701` | `16` / `17` | `+4.561` | `[−3.287, +14.161]` |
| `FAKE_017` | `20111030` | `2,159` | `46` / `93` | `+6.594` | `[+1.533, +11.061]` |
| `FAKE_017` | `20181010` | `2,874` | `28` / `28` | `+7.785` | `[−1.245, +15.287]` |
| `Rec1-2` | `20111020` | `723` | `17` / `14` | `+0.712` | `[+0.083, +1.925]` |
| `Rec1-2` | `20111021` | `1,400` | `26` / `19` | `+5.530` | `[+2.697, +8.594]` |
| `Rec1-2` | `20111029` | `0` | `0` / `0` | — | `not testable` |
| `Rec1-2` | `20111107` | `972` | `23` / `27` | `+2.994` | `[−0.631, +7.022]` |
| `Rec1-2` | `20181018` | `5,231` | `51` / `28` | `+4.373` | `[−0.139, +8.532]` |

### Diagnostic `10 km × 10 km` Grid Observations (Non-Binding)

- [DF_03_FAKE_017.png](results/DF_03_FAKE_017.png) and [DF_03_Rec1-2.png](results/DF_03_Rec1-2.png) show that **both `FAKE_017` and `Rec1-2` are very patchy**, not uniform bright beds.
- In `2011`, `FAKE_017` has strongly bright and strongly dim squares adjacent to each other inside the outline (range roughly `−26` to `+21 dB`); `Rec1-2` has outside squares brighter than any inside square.
- `2011` and `2018` cover different ground and should **not** be compared square by square.

---

## 4. Exploratory Radargram-Flag Inspection (`05_radargram_inspection.ipynb`)

Executed strictly **after** [RADARGRAM_CRITERIA.md](RADARGRAM_CRITERIA.md) (`6c62e2b`, pre-run note `3837abb`) was committed. **Exploratory only; cannot change any verdict.**

- **Self-checks:** `Bootstrap self-test PASSED: tested CI= [4.0, 4.0] dB`; **`Reproduction check PASSED: 7 flight baselines match A3.`**
- **Roll coverage & unit verification:**
  - `2011_Antarctica_DC8` (`40/40` frames): **`not checked`** (no `Roll` variable inside L1B radargram files).
  - `2018_Antarctica_DC8` (`17/17` frames): **`checked`**, `radians -> converted to deg` (per-frame medians `0.24–2.00°`, peaks up to `18.59°` during turns).

### 4.1 Candidate-Explanation Shares (`≥ 25%` + enrichment on bright inside `≥ 3 dB`)

- **None** of the four flags (`roll_gt_5deg`, `terrain_50m`, `terrain_100m_sens`, `noise_step_1km`) meets the candidate-explanation rule on **any** of the 7 testable flights (`candidate_explanation = False` or `not checked`).
- **2018 Roll:** **`0.0%`** of matched inside and bright inside traces exceed `5°` on both `FAKE_017 20181010` (`0.8%` outside) and `Rec1-2 20181018` (`0.0%` outside).
- **Notable non-enriched share:** On `FAKE_017 20181010`, `terrain_50m` flags `32.2%` of bright inside traces (`≥ 25%`), **but** flags `33.2%` of *all* inside traces (`32.2% < 33.2%` → fails enrichment). Similarly on `FAKE_017 20111030`, `terrain_50m` flags `18.9%` of bright inside vs `25.8%` of all inside (`40.2%` outside).

### 4.2 Separate Removal Contrasts (`baseline` vs. flagged windows removed from both sides)

| Target | Flight | Baseline `Δ` [95% CI] | Remove `roll` | Remove `terrain_50m` | Remove `terrain_100m` | Remove `noise_step_1km` |
| --- | --- | --- | --- | --- | --- | --- |
| `FAKE_017` | `20111021` | `+4.561 [−3.287, +14.161]` | `not checked` | `+4.371 [−3.667, +14.948]` | `+4.288 [−3.376, +13.973]` | `+4.849 [−3.357, +14.774]` |
| `FAKE_017` | `20111030` | `+6.594 [+1.533, +11.061]` | `not checked` | `+5.141 [−0.987, +9.695]` | `+7.082 [+1.615, +11.871]` | `+5.895 [+1.004, +10.368]` |
| `FAKE_017` | `20181010` | `+7.785 [−1.245, +15.287]` | `+7.712 [−1.338, +15.508]` | **`+11.465 [+1.375, +18.838]`** | `+8.016 [−1.063, +15.857]` | `+8.709 [−0.999, +15.855]` |
| `Rec1-2` | `20111020` | `+0.712 [+0.083, +1.925]` | `not checked` | `+0.802 [+0.106, +2.014]` | `+0.712 [+0.083, +1.959]` | `+0.712 [+0.081, +1.924]` |
| `Rec1-2` | `20111021` | `+5.530 [+2.697, +8.594]` | `not checked` | `+6.013 [+2.990, +9.410]` | `+5.723 [+2.943, +8.718]` | `+5.530 [+2.734, +8.649]` |
| `Rec1-2` | `20111107` | `+2.994 [−0.631, +7.022]` | `not checked` | `+2.202 [−1.637, +5.995]` | `+2.971 [−0.576, +6.888]` | `+2.994 [−0.729, +7.084]` |
| `Rec1-2` | `20181018` | `+4.373 [−0.139, +8.532]` | `+4.373 [−0.418, +8.571]` | `+3.982 [+0.022, +6.979]` | `+3.726 [−0.130, +6.820]` | `+4.372 [−0.250, +8.589]` |

Removing steep-bed (`≥ 50 m`) windows does **not** eliminate `FAKE_017`'s brightness — on `20181010` it increases from `+7.785` to `+11.465 dB` (`CI_lo > 0`).

### 4.3 Noise-Step Events & Within-Segment Contrasts

- **Zero** detected noise steps across all flights sit near a frame boundary (`near_frame_boundary = False` for every event).
- High-amplitude bed/ice-thickness undulations (`~500–2,100 m`) produce coupled `noise_db` and `surf_noise_db` swings — yielding **58 splits** on `FAKE_017 20111030`, **10** on `FAKE_017 20181010`, **11** on `Rec1-2 20111107`, and **14** on `Rec1-2 20181018`.
- Splitting flights into within-segment pairs leaves most `FAKE_017` segments `not testable`; the two testable `FAKE_017` segments are `20111021 2_s2` (`+8.525 [−0.124, +18.383]`, `479` matched) and `20111030 3_s36` (`+1.546 [−6.670, +10.856]`, `418` matched).
- On `Rec1-2`, testable within-segment contrasts include `20111020 2_s0` (`+0.712 [+0.098, +2.003]`), `20111021 3_s0` (`+5.530 [+2.787, +8.626]`), `20111107` with **opposite signs** (`5_s0 = −4.402 [−8.705, −1.493]`, `6_s2 = −0.599 [−2.633, +0.473]`, `6_s9 = +6.810 [+1.062, +11.655]`), and `20181018` (`1_s3 = +5.449 [−11.939, +12.788]`, `1_s12 = +7.276 [+2.706, +12.819]`).

### 4.4 Along-Track Flag Profiles (`results/RG_*.png`)

| Target | Flight / Segment | File |
| --- | --- | --- |
| `FAKE_017` | `20111021` seg 2 | [RG_FAKE_017_20111021_seg2.png](results/RG_FAKE_017_20111021_seg2.png) |
| `FAKE_017` | `20111030` seg 3 | [RG_FAKE_017_20111030_seg3.png](results/RG_FAKE_017_20111030_seg3.png) |
| `FAKE_017` | `20181010` seg 1 | [RG_FAKE_017_20181010_seg1.png](results/RG_FAKE_017_20181010_seg1.png) |
| `FAKE_017` | `20181010` seg 2 | [RG_FAKE_017_20181010_seg2.png](results/RG_FAKE_017_20181010_seg2.png) |
| `Rec1-2` | `20111020` seg 2 | [RG_Rec1-2_20111020_seg2.png](results/RG_Rec1-2_20111020_seg2.png) |
| `Rec1-2` | `20111021` seg 3 | [RG_Rec1-2_20111021_seg3.png](results/RG_Rec1-2_20111021_seg3.png) |
| `Rec1-2` | `20111029` seg 3 | [RG_Rec1-2_20111029_seg3.png](results/RG_Rec1-2_20111029_seg3.png) |
| `Rec1-2` | `20111107` seg 5 | [RG_Rec1-2_20111107_seg5.png](results/RG_Rec1-2_20111107_seg5.png) |
| `Rec1-2` | `20111107` seg 6 | [RG_Rec1-2_20111107_seg6.png](results/RG_Rec1-2_20111107_seg6.png) |
| `Rec1-2` | `20181018` seg 1 | [RG_Rec1-2_20181018_seg1.png](results/RG_Rec1-2_20181018_seg1.png) |

---

## 5. Limitations & Open Items

- **No subglacial water claim:** Neither same-flight brightness nor passing the roll/noise/terrain flags distinguishes subglacial water from smooth rock or saturated sediment.
- **Unchecked in `05_`:** `2011` aircraft roll (absent from L1B radargrams); 2D radargram echo images (only along-track profiles were plotted); off-nadir side echoes; gradual or between-flight gain drift.
- **Not yet done (required before selecting a follow-up study):**
  1. Matched **injection test** on `Rec1-2` (minimum detectable signal).
  2. **Slessor coverage screen** (`≥ 30` within-season crossovers in a `50 km` box, `≥ 19` qualifying placebos).
- **Local-only artifacts:** Raw A2/A3/05 CSVs and `defrost_all_traces.parquet` remain on Google Drive (`MyDrive/trailblizzard/outputs/02_defrost/`).
