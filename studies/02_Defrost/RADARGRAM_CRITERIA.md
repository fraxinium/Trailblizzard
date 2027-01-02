# 02_Defrost — Exploratory Radargram Inspection Criteria

> **Status:** Committed **before** inspecting any `02_Defrost` radargrams, **after** Stage 2 contrasts and `10 km × 10 km` grid maps (`b7ffd3c`) were seen.
> **Binding status:** **Exploratory only.** This inspection can suggest candidate causes for brightness or flag artefacts; it **cannot** change any preregistered Stage 2 verdict (`Rec1-2`, `FAKE_017`, `FAKE_011`, `FAKE_013`, `FAKE_024`).
> **Thresholds note:** All numerical thresholds below (`0.5 km`, `10` traces, `5°`, `3 dB`, `2 km`, `50 m`, `100 m`, `25%`, `100` matched traces, `5` blocks) are **chosen judgement calls**, not literature values.

---

## 1. Scope & Flights

- **Targets inspected:** `FAKE_017` and `Rec1-2` (comparison baseline). Other targets (`FAKE_011`, `FAKE_013`, `FAKE_024`) are **not** inspected in this pass.
- **Flights included:** **All testable `2011` and `2018` flights** for `FAKE_017` and `Rec1-2` (including `Rec1-2`'s `20111020` and `20111107`):
  - `FAKE_017`: `20111021`, `20111030`, `20181010`
  - `Rec1-2`: `20111020`, `20111021`, `20111029`, `20111107`, `20181018`
- Same rules apply identically to every flight.

## 2. Windows

- Divide each flight line into neighbouring **`0.5 km` along-track windows**.
- Require **at least `10` valid traces** per window. Windows with `< 10` valid traces are skipped for window-level tests.

## 3. Flag Rules

1. **Aircraft roll** *(banking tilts the antenna)*:
   - Flag a window if its **median `|roll| > 5°`**.
   - `roll` is **not** among the saved trace columns in `defrost_all_traces.parquet` (confirmed in `03_stage2_defrost_tests.ipynb` and `04_stage2_defrost_tests_a3.ipynb`). It must be read directly from the loaded radar frames (`print(list(ds.variables))`). If roll is unavailable in a frame, mark that frame **`not checked`**.

2. **Noise step (gain or clutter)** *(replaces the narrower "gain jump" label, since both noise windows lie within/below the ice and crevasses or surface clutter can raise them without an instrument change)*:
   - Column names verified against `03_stage2_defrost_tests.ipynb` and `04_stage2_defrost_tests_a3.ipynb`: **`noise_db`** and **`surf_noise_db`**.
   - Flag a step if **both** `noise_db` and `surf_noise_db` medians change by **at least `3 dB` in the same direction**, comparing the **`2 km` before** with the **`2 km` after** the candidate point.
   - **Split the flight** at any flagged noise step and compare inside vs. outside **only within a segment**.
   - Explicitly **note frame boundaries** near any flagged step.

3. **Terrain step** *(stand-in for a steep bed)*:
   - Flag a step if median ice thickness (`h_ice_m`) changes by **at least `50 m`** between neighbouring valid windows, including **across gaps up to `2 km`**.
   - Flag **both** windows bounding the step.
   - Report **`100 m`** as a non-binding **sensitivity check**.

## 4. Candidate-Explanation & Removal Checks

- **25% enrichment rule (same convention as Rule 2):** A flag is a candidate explanation for a flight only if flagged windows hold:
  1. **at least `25%`** of that flight's **bright matched inside traces** (`≥ 3 dB` above their matched control), **and**
  2. a **higher share** of bright matched inside traces than of all matched inside traces.
- **Shares:** Report flagged fractions separately for **inside** and **outside** matched traces.
- **Removal check:** Report each flight's contrast with flagged windows removed from **both** inside and outside, **for each flag separately**, along with the remaining matched trace and block counts.
- **Floors:** Any segment or post-removal comparison with **`< 100` matched traces** or **`< 5` blocks** on either side is marked **`not testable`**.
- **Visual images:** Radargram images are used only to **describe** what the flags show. A visual impression alone is recorded as an **observation**, not a cause.

## 5. Limits

- These checks **cannot** detect off-nadir echoes coming from to the side of the flight line.
- Gradual gain drift or **between-flight** gain offsets will slip through.
- Passing all three flags does **not** mean the bright echo is subglacial water.

## 6. Disclosure of Earlier Viewing

- **`02_Defrost` radargrams viewed prior to this commit:** **None.** (`studies/02_Defrost/results/DF_03_FAKE_017.png` and `DF_03_Rec1-2.png` are `10 km × 10 km` diagnostic grid maps, not radargrams.)
- **`01_Trailblizz` (Study #1) radargrams in the repo:** Six images exist at `studies/01_Trailblizz/results/rad1.png`–`rad6.png`, and `studies/01_Trailblizz/Auxiliary-Notebook.md` notes a visual check of `2014`/`2018` radargrams over `Rec1-2` (bed step/gap inside `Rec1-2`). Those were part of frozen baseline `v1.1-Trailblizz` (`9a9209f`).
- **Unchecked:** Whether loaded `xopr` DC-8 radar frames contain a `roll` variable (to be checked with `print(list(ds.variables))` on one loaded frame before running the roll check).

---

## Dated Implementation Note (2027-01-02, pre-run — no `02_Defrost` radargrams viewed yet)

- **`Roll` variable check:** Tested on one frame per year near `FAKE_017`:
  - `2011_Antarctica_DC8` (`Data_20111021_02_011`): no `Roll` variable (`['Time', 'GPS_time', 'Latitude', 'Longitude', 'Elevation', 'Surface', 'Data']`). Frames without `Roll` are marked `not checked`.
  - `2018_Antarctica_DC8` (`Data_20181010_02_001`): contains `Roll` and `Pitch`. Units are inspected per frame in `05_radargram_inspection.ipynb` (if no unit label is present, the fixed notebook assumes radians and prints summary stats to verify visually).
- **`Rec1-2` `20111029`:** Listed above, though Stage 2 found no inside traces for `Rec1-2` on that flight; expected empty / `not testable`.
- **Noise-step trace-flag window:** `±0.5 km` around a detected noise step (for share diagnostics and removal checks) is an implementation choice in `05_radargram_inspection.ipynb` rather than a rule specified in Section 3.
- **Radargram echo images:** `05_radargram_inspection.ipynb` plots along-track echo power, noise, thickness, and roll profiles; 2D radargram echo images are not yet drawn and require an additional plotting cell if needed.
- **Pre-run notebook fixes:** Before running `05_radargram_inspection.ipynb` on real data, fixed bugs caught in review (`frame_id` column name, `poly.buffer(10 km)` instead of envelope rectangle, filtering to each target's own frames, roll unit handling, separate segment plot axes, noise-step removal check, actual terrain gap distance, Stage 2 RNG seeds, A3 reproduction check).
