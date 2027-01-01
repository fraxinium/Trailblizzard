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
| **`FAKE_011`** | *(from `15_placebo_fake_lakes` grid)* | `574.30` | *confirm from grid* | *confirm from grid* | *confirm from grid* | Dim extreme (`−6.83 dB`, `2012`) |
| **`FAKE_024`** | *(from `15_placebo_fake_lakes` grid)* | `574.30` | *confirm from grid* | *confirm from grid* | *confirm from grid* | Dim extreme (`−6.13 dB`, `2011`) |
| **`FAKE_013`** | *(from `15_placebo_fake_lakes` grid)* | `574.30` | *confirm from grid* | *confirm from grid* | *confirm from grid* | Bright extreme (`+5.63 dB`, `2011`) |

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

Pass (Slessor Glacier lake) → **`Slessorium`**. Fail → **`[PLACEHOLDER]`** or methods/limits paper.

---

## 5. Amendment Log

- **`2027-01-01` (Frozen):** Initial preregistration locked with `M = 3.0 dB` (`2.0 dB` non-binding sensitivity), dual `25%` + enrichment overlap rule, `±45°` along-/across-flow sectors, and exact `Rec1-2` / `FAKE_017` coordinates from `lake outlines__Rec1-2.csv`.
