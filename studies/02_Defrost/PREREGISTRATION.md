# Defrost (`02_Defrost`) — Preregistration

**Status:** **FROZEN (`2027-01-01`)** — locked prior to running or inspecting any new Defrost results.  
**Baseline:** `01_Trailblizz` (`v1.1-Trailblizz`, official frozen, read-only)  
**Scope:** Exploratory follow-up (`FAKE_017` check, placebo outlier stress test, and `Rec1-2` same-flight / direction-sector robustness). Does **not** test for or claim subglacial water.

---

## 1. Targets & Coordinates

Outline source: `lake outlines__Rec1-2.csv` (`51`-vertex closed headerless `x,y` polygon, `EPSG:3031`, area **`574.30 km²`**; from Zenodo `18354195`, Feng et al., 2026).

| Target | Shift (`EPSG:3031`) | Area (`km²`) | Centroid (`EPSG:3031`, m) | Centroid (`WGS84`) | Bounds (`EPSG:3031`, m) | Note |
| --- | --- | ---: | --- | --- | --- | --- |
| **`Rec1-2`** | `(0, 0)` | `574.30` | `−453,729.2, 844,317.6` | `−81.19487°, −28.25321°` | `x=[−479,132.7, −424,249.0]`, `y=[832,141.2, 858,681.5]` | Reference target (`+3.68` to `+6.02 dB`; `2018` `null`) |
| **`FAKE_017`** | `(−75 km, +100 km)` | `574.30` | `−528,729.2, 944,317.6` | `−80.06321°, −29.24473°` | `x=[−554,132.7, −499,249.0]`, `y=[932,141.2, 958,681.5]` | Bright in `2011` (`+5.64 dB`) and `2018` (`+7.52 dB`) |
| **`FAKE_011`** | `(−75 km, −75 km)` | `574.30` | `−528,729.2, 769,317.6` | `−81.42388°, −34.49959°` | `x=[−554,132.7, −499,249.0]`, `y=[757,141.2, 783,681.5]` | Dim extreme (`−6.83 dB`, `2012`) |
| **`FAKE_024`** | `(−50 km, +100 km)` | `574.30` | `−503,729.2, 944,317.6` | `−80.17279°, −28.07689°` | `x=[−529,132.7, −474,249.0]`, `y=[932,141.2, 958,681.5]` | Dim extreme (`−6.13 dB`, `2011`) |
| **`FAKE_013`** | `(−75 km, 0 km)` | `574.30` | `−528,729.2, 844,317.6` | `−80.84997°, −32.05565°` | `x=[−554,132.7, −499,249.0]`, `y=[832,141.2, 858,681.5]` | Bright extreme (`+5.63 dB`, `2011`) |

*(WGS84 lat/lon computed directly via the analytical inverse polar stereographic projection for `EPSG:3031`: `a = 6378137.0 m`, `f = 1/298.257223563`, `φ_ts = −71°`, `λ_0 = 0°`.)*

---

## 2. Decision Rules (Evaluate in Order)

| Priority | Verdict | Condition |
| --- | --- | --- |
| **1** | **`not testable`** | Fewer than `100` matched traces **or** fewer than `5` `2 km` blocks on either side (inside or outside). Censored traces count toward the floor; censoring share must be reported. |
| **2** | **`known lake present`** | **Both** conditions hold for a single published outline (Wilson 2025, Livingstone 2022, or Feng 2026 `RecN1–14`): **(a)** at least **`25%`** of the matched inside traces that are **at least `M = 3.0 dB` brighter** than their controls fall inside that outline; **and (b)** that share is **strictly higher** than the outline's share of **all** matched inside traces (enrichment check). *(This does not by itself explain the brightness.)* |
| **3** | **`collapsed`** | The entire 95% confidence interval of the within-flight contrast lies below **`M = 3.0 dB`**. |
| **4** | **`setup or setting`** | With at least two testable flights or direction sectors, the brightness appears in only one. |
| **5** | **`still bright`** | 95% interval lies above `0 dB` within flight in **both** `2011` and `2018`, **and** in two opposite direction sectors that meet the floor. *(Means repeatable bright bed, not water.)* |
| **6** | **`inconclusive`** | Anything else, including wide intervals spanning both `0 dB` and a large jump. |

### Sensitivity & Reporting (Non-Binding)

- **`M = 2.0 dB`** is reported as a sensitivity check for Rule 3; it **cannot** change the verdict.
- Report raw values for every overlap test so readers can apply a different cut-off: count and `%` of bright traces (`≥ 3.0 dB` above controls) inside each outline, count and `%` of **all** matched inside traces inside each outline, and their ratio/difference.
- Keep all seasons separate; no cross-season pooling.
- With only one testable flight, flight consistency is **`not testable`**.

### Direction Sectors

- **Four sectors (`±45°`):** along-flow (`+0°`, `+180°`) and across-flow (`+90°`, `−90°`), so "two opposite sectors" remains well-defined.
- **Primary reference:** ice-flow direction taken from a published velocity map at each target centroid.
- **Fallback:** compass quadrants **only** if the velocity direction at the centroid is unreliable (record the reason).
- **Floor:** `100` matched traces **and** `5` `2 km` blocks, applied **per sector**.

---

## 3. Rationale & Limitations of Chosen Conventions

Neither `M = 3.0 dB` nor the `25%` overlap share is derived from theory or literature; both are **chosen conventions** locked before inspecting new Defrost results.

- **Why `M = 3.0 dB`:**
  - Corresponds to a factor of `2×` in linear power and matches the `3 dB` limit already used in Gate G2, so it was not invented after seeing new results.
  - *Caveat:* the link is loose—G2's `3 dB` bounds inter-pass calibration offset, not how small a lake contrast should be.
  - A lower value (e.g., `2.0 dB`) makes `collapsed` harder to reach; a higher value (e.g., `4.0 dB`) would call some `Rec1-2`-sized signals collapsed (`+3.68 dB`).
  - Because the **entire** 95% CI must fall below `3.0 dB`, and `Rec1-2` intervals span roughly `±2.4` to `±4.6 dB` around the estimate, wide intervals will mostly yield **`inconclusive`**.
- **Why `25%` overlap (+ enrichment check):**
  - Requires a known lake to cover a sizeable fraction of the bright signal rather than just grazing its edge (`10%` or `50%` could also be defended).
  - *Caveat:* a large outline could hold `25%` of bright traces by chance. Adding condition **(b)** (bright-trace share `>` all-matched-inside-trace share) catches that: e.g., if an outline holds `30%` of all traces and `30%` of bright traces, brightness is not concentrated there.
- The `100`-trace and `5`-block floors are likewise pragmatic suggestions, not empirically validated thresholds.
- Any matched injection test on `Rec1-2` is a separate add-on and does not modify these frozen rules.

---

## 4. Next-Route Gate (Coverage Screen Only)

Before measuring brightness at any new region:

- **`≥ 30`** within-season crossovers in a `50 km` box
- **`≥ 19`** qualifying placebos

Pass → proceed to a new preregistered follow-up study. Fail → publish a methods-and-limits paper (or select a better-covered region).

---

## 5. Amendment Log

- **`2027-01-01` (Frozen):** Initial preregistration locked with `M = 3.0 dB` (`2.0 dB` non-binding sensitivity), dual `25%` + enrichment overlap rule, `±45°` along-/across-flow sectors, and exact `Rec1-2` / `FAKE_017` coordinates from `lake outlines__Rec1-2.csv`.
- **`2027-01-01` (Amendment A1 — Exploratory Grid Map):** Polygon remains the **sole** basis for the verdict. An exploratory **`10 km × 10 km` square grid** over each target outline **`+ 20 km` margin** (size and origin fixed in `EPSG:3031` before looking, aligned to `10 km` multiples) is added strictly as a diagnostic map to see whether brightness is concentrated or spread out, catch edge features, and overlay with ice speed, bed height, and flight lines. Every square displays its trace count; thin squares (`< 100` matched traces or `< 5` `2 km` blocks) are labeled **`not testable`** and left uncolored. Each square is compared against thickness- and noise-matched background; `2011` and `2018` remain separate. Any bright patch is a **lead for new data**, never a second target tested on the same traces.
- **`2027-01-02` (Amendment A2 — Pre-Run Rule Tightening, before any brightness is read):**
  1. Velocity is `unreliable` if missing (`NaN`), `speed = 0`, or `σ_θ > 22.5°` (independent-error approximation). This limit was proposed before the velocities were read and logged afterwards. All five targets pass (`reliable`; no compass fallback triggered).
  2. A flight or sector is `testable` if it meets `≥ 100` matched traces **and** `≥ 5` `2 km` blocks on each side.
  3. Seasons are never pooled.
  4. **`collapsed` (Rule 3):** `2011` and `2018` **each** have at least one testable flight, **and** every testable flight in both seasons has its 95% CI entirely below `M = 3.0 dB`.
  5. **`setup or setting` (Rule 4):** Within one season, among at least `2` testable flights (or sectors), **exactly one** has its 95% CI lower bound `> 0 dB`, **and** the 95% CI of its difference from **each** of the other testable flights (or sectors) is strictly above `0 dB`. Flights and sectors are compared separately.
  6. **`still bright` (Rule 5):** `2011` and `2018` **each** have at least one testable flight, **all** with 95% CI lower bound `> 0 dB`. The **same** opposite sector pair (`along_down`/`along_up` or `across_right`/`across_left`) is testable and has 95% CI lower bound `> 0 dB` in **both** seasons.
  7. A small positive CI, such as `[+0.5, +2.5]` dB, is still labeled `collapsed` under `M = 3.0 dB`.
- **`2027-01-02` (Amendment A3 — Post-Hoc Secondary Check, added after A2 results were seen):**
  - *Primary vs. secondary:* **A2 remains primary** (committed and pushed at `ef69aeb`, `2027-01-02 17:20:35 +05:30`, **before** the first Stage 2 run attempt at `17:29:49` and first results pasted at `17:49:44`). **A3 is secondary** and was added **after** the A2 Stage 2 results were seen.
  - *Separate files:* `03_stage2_defrost_tests.ipynb` is kept untouched at the A2 version (`4b18c4a`); all A3 edits live in `04_stage2_defrost_tests_a3.ipynb` and write to `stage2_tests_a3/` (original `stage2_tests/` outputs untouched).
  - *Reason:* Code audit of `03_stage2_defrost_tests.ipynb` against the `01_Trailblizz` baseline (`13_task7_bed_strength.ipynb` / `15_placebo_fake_lakes.ipynb`) found that `03` used a **one-sided** bootstrap (resampling inside `2 km` blocks only, ignoring outside-block variance), caliper-scaled matching instead of pooled z-score matching, a missing `.astype(int)` bug on `b_out`'s `x_m` key, a single shared RNG seed across Rule 4 comparisons, unrestricted far-field frame traces as the diagnostic grid background, and no automated Rules 1–6 evaluator (**A2 verdicts were worked out by hand**; the automated table was run only for A3).
  - *Unchanged:* `M = 3.0 dB` (`2.0 dB` sensitivity), `25%` + enrichment overlap rule, `100`-trace / `5`-block floors, `150 m` / `3.0 dB` calipers, `±45°` flow-aligned sectors, and all A1/A2 rules.
  - *Rule 2 note:* No trigger from the Wilson 2025 (`156` outlines) and Feng 2026 (`RecN1–14`) outlines; Livingstone 2022 is `not testable` (points only). `RecN11–14` were checked directly from Zenodo `18354195` (`results/02_recn11_14_rule2_check.md`; all `687.8–1,064.2 km` away). Excluding `Rec1-2`'s own Feng outline from Rule 2 was a **judgement call** (Rule 2 names `RecN1–14`, and self-enrichment fails `100% > 100%`).
  - *`FAKE_024` note:* Consistently dimmer (`−6.13` / `−3.36 dB` A3; `−5.88` / `−3.34 dB` A2), but with only **1 testable flight per year**, flight consistency is **`not testable`**.
  - *Corrected implementation in `04_stage2_defrost_tests_a3.ipynb`:*
    1. **Two-sided independent block bootstrap** matching `13_task7_bed_strength.ipynb` (`wi @ S @ wo / wi @ C @ wo`), reporting `n_unique_out` (with `n = 120` self-test reaching the bootstrap: `tested, CI=[4.0, 4.0] dB`).
    2. **Pooled z-score matching** (`(h - h_mu)/h_sd`, `(n - n_mu)/n_sd`) matching `13_task7_bed_strength.ipynb` / `15_placebo_fake_lakes.ipynb`, reporting `n_unmatched_in`.
    3. **Fixed integer 2D grid block keys** (`floor(x/2000).astype(int)_floor(y/2000).astype(int)`) for both inside and outside *(note: `01_Trailblizz` used along-track per-frame `fid_b{k}` blocks; `defrost_all_traces.parquet` does not store `dist_km`, so fixed integer 2D grid blocks are used consistently here and documented)*.
    4. **Independent deterministic RNG seed** per `(target, year, group_type, group_name)` via SHA-256 for Rule 4 pairwise difference bootstraps.
    5. **Diagnostic grid background** restricted to `target + 20 km` buffer (diagnostic only; never affects verdicts).
    6. **Sectors:** pooled-within-season remains primary; each row lists contributing `flight_date`s, plus a non-binding within-flight sector table (`stage2_sectors_within_flight.csv`).
    7. **Automated Rules 1–6 + A2 verdict cell** with hard file-existence assertions for Feng 2026 and Wilson 2025.
