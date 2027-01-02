# Auxiliary Notebook (`02_Defrost`)

Log API differences, unexpected data quirks, preregistration amendments, literature checks, and environment changes here.

## 2027-01-01
- **Baseline locked:** Marked **`v1.1-Trailblizz`** (`9a9209f`) as the official frozen release of `01_Trailblizz` (read-only) in `README.md` and `CITATION.cff`.
- **Preregistration frozen (`studies/02_Defrost/PREREGISTRATION.md`, commit `f838f19`):**
  - Strictly exploratory follow-up (`FAKE_017` check, placebo outlier stress test, and `Rec1-2` same-flight / direction-sector robustness). Does **not** test for or claim subglacial water.
  - Rules 1–6 frozen in order on the `Rec1-2`-shaped polygon (`574.30 km²`): `M = 3.0 dB` primary (`2.0 dB` non-binding sensitivity), dual `25%` + enrichment overlap rule, `±45°` along-/across-flow sectors (`100` matched traces / `5` `2 km` blocks per sector).
  - Documented both `M = 3.0 dB` and `25%` overlap explicitly as **chosen conventions** (judgement calls).
- **Amendment A1 (logged in `PREREGISTRATION.md`, uncommitted):**
  - Added exploratory **`10 km × 10 km` square grid** (`+20 km` margin, `EPSG:3031` origin snapped to `10 km` multiples) strictly as a diagnostic map; polygon remains the **sole** basis for the verdict. Thin squares (`< 100` matched traces or `< 5` `2 km` blocks) are labeled `not testable` and left uncolored; `2011` and `2018` kept separate; bright patches are leads for new data only.
- **Exact target coordinates computed from `lake outlines__Rec1-2.csv` (`51` vertices, `EPSG:3031`, `574.30 km²`):**
  - `Rec1-2` `(0, 0)`: `−453,729.2, 844,317.6 m` (`−81.19487°, −28.25321°`)
  - `FAKE_017` `(−75, +100 km)`: `−528,729.2, 944,317.6 m` (`−80.06321°, −29.24473°`)
  - `FAKE_011` `(−75, −75 km)`: `−528,729.2, 769,317.6 m` (`−81.42388°, −34.49959°`)
  - `FAKE_013` `(−75, 0 km)`: `−528,729.2, 844,317.6 m` (`−80.84997°, −32.05565°`)
  - `FAKE_024` `(−50, +100 km)`: `−503,729.2, 944,317.6 m` (`−80.17279°, −28.07689°`)
- **Stage 1 desk & literature check (`results/01_stage1_map_check.md`):**
  - Great-circle distances from `FAKE_017`: `Rec1-2` `127.1 km` S; `Slessor1` `76.4 km` E; `Slessor2` `151.1 km` E; `Slessor3` `153.0 km` E.
  - Regional surveys: BAS `2001/02` Coats Land, `ICEGRAV 2012/13`, Operation IceBridge DC-8 (`2011–2018`).
  - **6 verified DOIs:** Diez et al. (2018) (`10.1002/2017GL076601`), Diez et al. (2019) (`10.1029/2018JF004799`), Li, Lu & Siegert (2020) (`10.3389/feart.2020.00294`), Rippin et al. (2006) (`10.3189/172756506781828467`), Shepherd, Bamber & Ferraccioli (2006) (`10.1016/j.epsl.2006.01.068`), and **Fan et al. (2022)** (`10.3390/rs14040898`, corrected from "Ma et al. 2022" — Chao Ma is 4th author).
- **Stage 1 Colab coverage audit (`notebooks/01_stage1_coverage_audit.ipynb`, zero brightness read):**
  - **Feng 2026 (`new_outlines.geojson`) overlap:** `Rec1-2` `100.0%` (`0.00 km`); `FAKE_017` `0.0%` (nearest edge `79.57 km`); `FAKE_024` `0.0%` (`59.30 km`); `FAKE_011` `0.0%` (`19.23 km`); `FAKE_013` `0.0%` (`5.07 km`).
  - **Bug fixed in `01_stage1_coverage_audit.ipynb`:** `flight_date` parser used `split('_')[0]` (returning `'Data'`); fixed to `split('_')[1]` (for `Data_YYYYMMDD_...`). Replaced deprecated `unary_union` with `union_all()`.
  - **DC-8 flight counts (`+20 km` margin):**
    - `FAKE_017`: `2011: 2` (`20111021, 20111030`; `24` fr), `2012: 1` (`20121102`; `2` fr), `2014: 1` (`20141108`; `5` fr), `2016: 0`, `2018: 2` (`20181010, 20181018`; `11` fr) → flight consistency testable in **both `2011` and `2018`**.
    - `Rec1-2`: `2011: 4` (`16` fr), `2012: 1` (`9`), `2014: 2` (`12`), `2016: 1` (`9`), `2018: 1` (`6`) → single-flight in `2012/2016/2018`.
    - `FAKE_011`: `2011: 3` (`13` fr), `2012: 1` (`2`), `2014: 2` (`5`), `2016: 1` (`3`), `2018: 1` (`9`).
    - `FAKE_013`: `2011: 3` (`24` fr), `2012: 1` (`4`), `2014: 1` (`4`), `2016: 1` (`4`), `2018: 1` (`2`).
    - `FAKE_024`: `2011: 4` (`16` fr), `2012: 0`, `2014: 1` (`2`), `2016: 0`, `2018: 2` (`12`).
    - Notable: `20181018` (flagged in `01_Trailblizz` Task 5 for `Data_20181018_01_010`) crosses `Rec1-2`, `FAKE_017`, `FAKE_013`, and `FAKE_024`.
  - **Fixed `10 km` grids saved:** `FAKE_011: 88` (`18` inside), `FAKE_013: 77` (`16`), `FAKE_017: 77` (`16`), `FAKE_024: 70` (`14`), `Rec1-2: 70` (`14`).
- **Environment quirk (`itslive` pip hang):**
  - `!pip -q install "xopr==0.7.0" itslive` hung `10+ min` in Colab due to `pip` dependency backtracking. Removed `itslive` from the Stage 2 notebook install cell and replaced it with direct MEaSUREs `NSIDC-0484` NetCDF lookup.

## 2027-01-02
- **Stage 2 held pending pre-run preregistration & velocity prerequisites (review check):**
  - Do **not** run Stage 2 on compass quadrants before checking the velocity map: preregistration allows compass fallback **only** when ice-flow direction at the centroid is **unreliable**, not merely unlooked-up.
  - **Angle convention verified in `assign_sector`:** `az = np.degrees(np.arctan2(x - cx, y - cy)) % 360.0` in `EPSG:3031` coordinates. Therefore `FLOW_AZIMUTH_DEG` expects **grid azimuth** (clockwise from `+y` / grid north), **not** true north (they differ by `~28–35°` across these longitudes).
  - *Note on fallback labels:* When `flow_az_deg is None`, `['N', 'E', 'S', 'W']` is also aligned to grid north `+y` rather than true north.
- **Notebook for velocity lookup notebook added:**
  - Added `notebooks/02_velocity_azimuth_lookup.ipynb` (JSON validated): reads `MyDrive/trailblizzard/data/antarctica_ice_velocity_450m_v2.nc` (`NSIDC-0484 v2`, `450 m`), computes `speed`, `grid_az_deg`, `true_az_deg`, and propagated `sigma_deg`, and saves `velocity_azimuth_table.csv` to `outputs/02_defrost/stage1_coverage/`.
- **Centroid velocity lookup completed (`02_velocity_azimuth_lookup.ipynb`, `NSIDC-0484`, `450 m` NetCDF, `1995–2016`, `product_version: ''`):**
  - `Rec1-2`: `vx=−194.36, vy=−169.14, ex=1.25, ey=1.56, speed=257.65 m/yr, grid=229.0°, true=257.2° ±0.3°` → **`reliable`**
  - `FAKE_017`: `vx=−282.17, vy=−335.53, ex=1.37, ey=1.53, speed=438.41 m/yr, grid=220.1°, true=249.3° ±0.2°` → **`reliable`**
  - `FAKE_011`: `vx=−478.77, vy=−91.12, ex=0.77, ey=1.11, speed=487.36 m/yr, grid=259.2°, true=293.7° ±0.1°` → **`reliable`**
  - `FAKE_013`: `vx=−93.06, vy=67.02, ex=1.03, ey=1.38, speed=114.68 m/yr, grid=305.8°, true=337.8° ±0.6°` → **`reliable`**
  - `FAKE_024`: `vx=−5.78, vy=8.66, ex=2.52, ey=2.56, speed=10.41 m/yr, grid=326.3°, true=354.4° ±13.9°` → **`reliable`**
  - All 5 targets pass `σ_θ ≤ 22.5°` (no compass fallback needed). Saved to `velocity_azimuth_table.csv` and recorded in `results/01_stage1_map_check.md`. Updated `FLOW_AZIMUTH_DEG` in `notebooks/03_stage2_defrost_tests.ipynb`.
  - *Observation:* `FAKE_017` sits in fast ice flow (`438.41 m/yr`), while `FAKE_024` (`25 km` E) is in slow flow (`10.41 m/yr`, `±13.9°`).
- **Amendment A2 locked in `PREREGISTRATION.md` (before any brightness is read):**
  - Tightened Rules 3–5 per review: `σ_θ ≤ 22.5°` (all 5 targets `reliable`, no compass fallback); `testable` = `≥ 100` matched traces & `≥ 5` `2 km` blocks per side; seasons never pooled; **`collapsed`** requires `≥ 1` testable flight in **both** `2011` and `2018` with every testable flight's 95% CI `< 3.0 dB` (small positive CIs like `[+0.5, +2.5]` still count as `collapsed`); **`setup or setting`** requires exactly one testable flight/sector with `ci_lo > 0` **and** pairwise difference 95% CI `> 0` vs every other testable flight/sector in that season (flights & sectors tested separately); **`still bright`** requires `≥ 1` testable flight in both `2011` and `2018` all with `ci_lo > 0`, plus the **same** opposite sector pair testable and `> 0` in both seasons.
  - Added Rule 4 pairwise difference bootstrap test to `notebooks/03_stage2_defrost_tests.ipynb` (`stage2_rule4_diff_tests.csv`).
- **Completed (Stage 2 A2/A3, Rule 2, `05_` exploratory inspection, and `REPORT.md`):**
  - **Stage 2 A2 primary (`03_stage2_defrost_tests.ipynb`, `4b18c4a`) & A3 secondary (`04_stage2_defrost_tests_a3.ipynb`, `b7ffd3c`):** All five verdicts identical (`Rec1-2`, `FAKE_017`, `FAKE_011`, `FAKE_013` → `inconclusive`; `FAKE_024` → `collapsed`, flight consistency `not testable`). A2 verdicts worked out by hand; A3 automated table.
  - **Rule 2:** No trigger from Wilson 2025 (`156/156` outlines) or Feng 2026 (`RecN1–14`, incl. `RecN11–14` verified at `687.8–1,064.2 km` in `results/02_recn11_14_rule2_check.md`); Livingstone 2022 `not testable` (points only). Excluding `Rec1-2`'s own Feng outline noted as a judgement call.
  - **Exploratory radargram-flag criteria (`RADARGRAM_CRITERIA.md`, `6c62e2b`; pre-run note `3837abb`):** Committed **before** opening any `02_Defrost` radargrams. `Roll` check found `2011_Antarctica_DC8` lacks `Roll` (`not checked`), while `2018_Antarctica_DC8` has `Roll` in radians (converted to deg).
  - **Exploratory inspection run (`05_radargram_inspection.ipynb`, `2027-01-02 21:41:42 +05:30`):** Both checks passed (`Bootstrap self-test PASSED: tested CI= [4.0, 4.0] dB`; `Reproduction check PASSED: 7 flight baselines match A3`). Zero candidate explanations triggered (`0.0%` inside/bright inside roll `> 5°` in 2018; zero noise steps near frame boundaries; removing `terrain_50m` does not eliminate `FAKE_017`'s brightness). Saved 10 renamed profile plots (`results/RG_*.png`).
  - **Final report:** Written at `studies/02_Defrost/REPORT.md` (method-and-limits framing; no water claim; next follow-up study deferred until after the injection test and coverage screen).
