# Preregistration: Trailblizzard — Recovery Glacier Discovery Pipeline (v3 Hybrid)

**Status:** G0 Conditional Go (2026-12-29) — narrowed to **Rec1-2 case study**; **Task 4 Physics Analysis Plan APPROVED & FROZEN (2026-12-29)** prior to any bed-strength result  
**Start date:** 2026-12-28 (target timeline kick-off: 2027-01-04)  
**Target region:** Recovery Glacier, East Antarctica — **primary target: `Rec1-2`** (`Rec2` set aside, `RecN2` supporting only)  
**CRS:** EPSG:3031 (Antarctic Polar Stereographic)  
**Active brief:** `ANTIGRAV_HANDOFF.md` (2026-12-29) overrides older `v2`/`v3` plans where they differ.

---

## 1. Hypotheses (Frozen Prior to Test Inspection)

- **H1 (Active Lakes vs. Radar Bed):** Beds inside ICESat-2 / CryoSat-2 active-lake outlines do not differ from matched surrounding beds in attenuation-corrected relative reflectivity and abruptness.  
  - *Note:* Both rejecting H1 and tightly bounding the maximum detectable patchy water body (given Diez et al., 2019) are valid, publishable outcomes.
  - *Buffer sensitivity:* Evaluate with `0 km`, `2 km`, and `5 km` outline buffers.
  - *Epoch separation:* Analyze **ICESat-era (2003–2009)** and **ICESat-2-era (2018+)** lakes separately; never treat a post-2018 active lake as contemporaneous ground truth for 2011–2014 radar.
- **H2 (Off-Bed / Basal Accretion Packages):** Off-bed reflector packages occur preferentially downstream of hydraulic-potential ($\phi$) saddles and adverse bed slopes.
- **H3 (Grid Discrepancies):** Large radar-minus-grid bed differences (BedMachine v4, Bedmap3) occur where grid survey support (`data_count` / non-source masks) is weak.

## 2. Gate G0 Decision & Proposed `Rec1-2` Analysis Plan

> **G0 decision: conditional go, scope narrowed to a case study of Rec1-2.**  
> Echo seen at picked points: 76% inside, 65% outside (threshold 70%). **Note:** these `Rec1-2` echo-presence results had **already been seen** before the analysis plan below was written.  
> Rec2 set aside (bed hidden in the viewed frames). RecN2 supporting only.  
> Original aim of 3+ usable lakes not met.  
> **Before comparing echo strength:**
> - match outside controls on ice thickness and near-surface noise;
> - analyse 9.5 MHz and 50 MHz seasons separately, report all seasons;
> - treat missing echoes as "weaker than noise", never drop them;
> - test both brighter and dimmer.

### Approved Physics Analysis Plan *(FROZEN 2026-12-29, prior to any bed-strength result)*

- **Observable:** Power at the bed peak (`ds.Data` confirmed linear `radar echo power`, `float32`, so `10 * log10` is exact); correct geometric spreading; evaluate attenuation as a **range of rates**, not one fixed value.
- **Window non-overlap guard:** Primary `W = 0.50 µs`, `GAP = 2.0 µs`, `THR = 6.0 dB`. Enforce `assert gap > 2 * w` in code so signal and noise windows can never overlap.
- **Controls:** Outside controls matched on ice thickness and near-surface noise, chosen **without looking at bed power**.
- **Censoring:** Missing echoes treated as below the noise level (censored / "weaker than noise"), never dropped.
- **Bandwidth separation:** `9.5 MHz` (`2009–2012`) and `50 MHz` (`2014–2018`) analysed separately; all seasons reported.
- **Statistics:** Two-sided test (brighter and dimmer); block bootstrap along track (traces are not independent); synthetic injection to determine the smallest detectable difference.
- **Approved additions from Lindzey et al. (2020):**
  1. Repeat the inside-vs-outside comparison with the `Rec1-2` outline **shrunk and enlarged** (`−2 km` and `+2 km`, fixed prior to running the strength test) to guard against misplaced outlines mixing inside and outside.
  2. Treat **hydraulic potential** lows/flats as a **secondary, exploratory check** (not a primary test).
- **Context note:** Echoes appearing *more* often inside `Rec1-2` (76% vs 65%) does **not** contradict Hills (2024) finding *weaker* echoes at Whillans active lakes (different observables), and provides **no** evidence of water on its own.
- **Deferred:** Autoencoder, 5-detector pipeline, and bulk download of all frames remain deferred unless the physics comparison gives a reason to revisit.

### Post-Task-7 Amendment *(ADDED 2026-12-30, after seeing Task 7 results; thresholds unchanged, old results kept)*

1. **(a) Within-season matching:** Match inside and outside traces **within each season**, then pool the matched pairs (no cross-season pairing, e.g., 2014 inside vs. 2018 outside).
2. **(b) Dropped unpicked traces:** Report dropped unpicked traces, inside and outside, per season (never silently exclude them).
3. **(c) Control reuse & two-sided block resampling:** Report unique outside traces used and maximum reuse count per outside trace; resample **outside** blocks as well as inside blocks in the bootstrap uncertainty estimate.
4. **(d) Injection result invalid:** Mark the Task 7 synthetic injection result **invalid** (it compared random, unmatched traces drawn from the same pool rather than the matched-control design). Replace false-alarm checking with a **placebo test** using fake lake outlines where no lake is known.
5. **(e) Task 3 threshold outputs:** Run Task 3 at `3`, `6`, and `10 dB` (with outputs saved in the notebook).

*Note on Task 5 hand-check:* The blind check was not fully blind to location (thumbnails carried inside/outside labels), and `64.9%` is not population-level sensitivity because traces were sampled 50/50 on `echo_seen=True`/`False`.

*Hold:* Do not quote pooled Task 7 numbers (`+4.32` / `+5.60 dB`), sensitivity table, or injection detection limit until the amended Task 7 notebook is re-run with saved outputs. Old results are retained in `NOTES.md` for auditability. Do **not** re-run yet.

#### Addendum *(ADDED 2026-12-30, before re-run; no values changed)*

1. **(f) Gate G2 reflectivity crossover check:** Run the G2 reflectivity crossover check, within and between seasons, before quoting any reflectivity result. (If crossover bias exceeds `3 dB`, drop reflectivity claims per Gate G2.)
2. **(g) Code-only settings recorded:** Caliper `150 m` (ice thickness) and `3 dB` (near-surface noise); `2 km` blocks; `B = 2000` bootstrap resamples; near-surface window `2–4 µs` below surface; headline attenuation rate `N_a = 12 dB/km`; missing echo assigned `noise + 6 dB` (detection-limit value, averaged as if measured).
3. **(h) Two-sided block bootstrap weighting:** Resample inside and outside blocks independently, weighting each matched pair by the product of its two block counts.
4. **(i) Frame & control coverage checks:** Report whether `2009–2010` frames exist near `Rec1-2`, and how many outside controls fall inside other published lake outlines.
5. **(j) Buffer precedence:** Section 2 buffers (`−2 km` and `+2 km`, around `0 km`) replace those listed in H1 (`0 km`, `2 km`, `5 km`).
6. **(k) Outstanding items:** Smallest detectable difference remains owed (pending a valid matched/placebo design); hydraulic-potential exploratory check has not yet been run.

#### Gate G2 Crossover Definition *(APPROVED 2026-12-30, before running G2)*

1. **(l) G2 definition:** A crossover uses traces within `100 m` of the intersection, from two different passes, giving one value per intersection (median). Same band only. Power is corrected as in Task 7 (`N_a = 12 dB/km`). Only traces with a detected echo on both passes are used; one-sided detections are counted and reported *(note: counting dropouts shows them, but does not remove the bias from using detected-only echoes)*. Intersections inside `Rec1-2` enlarged by `2 km` are excluded, since the bed there may have changed. Within a season the difference is later minus earlier pass; between seasons it is reported for each season pair. Bias is the median signed difference. Also report median absolute difference and median bed-elevation difference. A group with fewer than `30` intersections is **`not testable`**. A within-season bias above `3 dB` fails that season's reflectivity claim. A between-season bias above `3 dB` forbids comparing those seasons' strengths. Median absolute bed difference above `50 m` fails the picks. `250 m` radius is reported as a sensitivity check only. *(Judgement call acknowledged: applying failure season by season rather than project-wide is looser than the original Section 3 wording, approved because amended matching never compares across seasons.)*
2. **(l1) Per-flight check (revised 2026-12-30):** Within each season, for each flight (date and segment), take its differences against **all other flights in that season**, always **this flight minus the other**; at least `30` intersections and an absolute median above `3 dB` fails that season. *(Replaces the earlier per-flight-pair wording, which rarely reaches 30 intersections for any single pair.)*
3. **(l2) Pooled-value gating:** Pooled values use only seasons that pass; failed and `not testable` seasons are still reported, labelled.
4. **Control decision (other lake outlines):** The main result keeps outside controls that fall in other published lake outlines; a second row excludes them.

## 3. Proposed Gate Thresholds (G0–G7)

| Gate | Go Criterion | No-Go Action |
|---|---|---|
| **G0 Audit** | 3+ lake outlines crossed by radar; 500+ line-km; 5+ crossovers; 2+ sources independent of OPR radar (ATL11 + ≥1 other); download est. ≤ 16 GB (cap 20 GB); no published duplicate | Narrow hypotheses or switch to David Glacier |
| **G1 QA** | ≥ 90% frames load; on 100 hand-checked columns, artefact flags achieve precision ≥ 0.9 and recall ≥ 0.9 | Fix QA filters |
| **G2 Physics** | Crossover median abs bed diff ≤ 50 m; reflectivity bias ≤ 3 dB (evaluate within-season & between-season separately); unit tests pass | Fix picks/datum/attenuation; drop reflectivity claims if failed |
| **G3 Detectors** | On injections, ≥ 50% recovery for reference size & SNR at ≤ 1 false alarm / 100 line-km; positive/dry controls behave as expected | Revise or publish as insensitive |
| **G4 ML** | Masked autoencoder beats PCA by ≥ 0.10 recall at equal FAR (95% bootstrap CI > 0) | Keep PCA |
| **G5 Labels** | Two-labeller Cohen's $\kappa$ ≥ 0.6 on 30 blind candidates | Tighten label definitions |
| **G6 Freeze** | (1) Same weights + inputs rerun: top-50 overlap ≥ 98%; (2) Full retrain from manifest: top-50 overlap ≥ 90% | Fix nondeterminism |
| **G7 Preprint** | Every listed candidate has an Evidence Card (PDF + JSON), Tier A or B, and expert review | Publish as null or sensitivity study |

## 4. Additional Controls & Risk Notes

- **"No bed" deep-trunk class:** Retained as an explicit class with line-km accounted for (never dropped).
- **Vertical datum:** All elevations converted to a single vertical datum before differencing (verify GPS ellipsoidal vs. geoid for each radar source at G0).
- **Float16 policy:** Only *after* dB conversion and normalization; round-trip error verified `< 0.05 dB`. Coords, times, picks, and physics features stay `float64` / `float32`.
- **Download cap:** 20 GB total (requires explicit user approval to exceed, regardless of Google Drive quota).

## 5. Change Log

| Date | Change | Reason |
|---|---|---|
| 2026-12-28 | Adopted v3 Hybrid (Local < 5 GB + Colab CPU/T4 + Google Drive archive) | Minimize local disk/GPU requirements while preserving Gate G6 reproducibility and provenance |
| 2026-12-28 | Initialized repo scaffold and Phase 0 Colab notebooks | Step 1 of v3 Section 8 |
| 2026-12-29 | **Gate G0 Conditional Go:** narrowed H1 scope to **Rec1-2 case study** (`Rec2` bed hidden by haze; `RecN2` very faint / supporting only; 3+ usable lakes not met; outside echo presence 65% vs 70% target) | Lake-outline audit (`04–08`) supersedes hand-drawn AOI (`430 frames / 21,294 km`); 191 frames near outlines, 86 frames / 1,490 unique km / 115 crossovers / 2.33 GB within 10 km of SF2018 lakes |
| 2026-12-29 | Deferred autoencoder, 5-detector pipeline, and bulk downloads | Revisit only if physics-based Rec1-2 bed-echo strength comparison gives a reason |
| 2026-12-30 | **Post-Task-7 Amendment** (after seeing Task 7 results; thresholds unchanged, old results kept) | Code audit flagged cross-season matching in pooled/sensitivity rows, invalid unmatched injection test, dropped unpicked traces, and ignored outside-control reuse in bootstrap; pooled results placed on hold pending amended re-run |
| 2026-12-30 | **Pre-rerun Addendum (f–k)** (no values changed) | Recorded G2 reflectivity crossover check requirement, code-only settings, independent inside/outside block bootstrap weighting, 2009–2010 & other-lake control checks, Section 2 buffer precedence, and outstanding SDD / hydraulic-potential items |
| 2026-12-30 | **Rule (l), (l1), (l2) & control decision** (before running G2) | Defined Gate G2 crossover check (`100 m`, `≥ 30` intersections, `3 dB`, `50 m`, `250 m` sensitivity), added per-flight-pair check (`l1`), pooled gating (`l2`), and other-lake control reporting |
| 2026-12-30 | **Rule (l1) revised** (after 10 km run returned `not testable` for all 5 seasons with 0–1 within-season intersections; before any testable/widened G2 run) | Replaced per-flight-pair `(l1)` with per-flight `(l1)`: each flight minus all other flights in that season (`≥ 30` intersections and `|median| > 3 dB` fails the season). Also added unpicked-crossover counting, missing-bed-elev `not testable` guard, segment-gap splitting, and crossing-angle reporting |
| 2026-12-30 | **Gate G2 query box widened (`10 km` → `50 km`)** | The hardened `10 km` run (`a58e3a7`) still had only `0–1` within-season intersections outside `Rec1-2 + 2 km` (`not testable` for all 5 seasons). Expanded `QUERY_BUFFER_KM` to `50.0` (all thresholds and rules unchanged; same `2011–2018` DC-8 collections) to reach testable counts |
| 2026-12-30 | **Placebo notebook 15 positive control & audit notes** *(before re-run)* | Recorded flaws noted after first placebo run (all 5 seasons `not testable`): (1) add **positive control** running real `Rec1-2` through notebook 15 — **pass rule:** every season's matched count equals Task 7 (`2011: 3097`, `2012: 1713`, `2014: 4908`, `2016: 3345`, `2018: 5231`) and `Δ` agrees within `0.01 dB`, with an unchanged placebo table; (2) log code-only `n_out >= 100` filter; (3) note size filter uses picked `n_in_fake >= 0.5 * real_n_in_total` (matching Task 7's `n_in_total`, not `n_matched`); (4) note `25 km` grid overlaps (~55 km E–W lake width) and `135 km` search radius vs `~141 km` corner shift. No thresholds lowered (`N >= 19`, `50%` rule unchanged) |
| 2026-12-30 | **Placebo overlap-count rule** *(before running overlap count)* | Two placebos overlap if their outlines intersect. For each season, report the largest set in which no two overlap, chosen **without looking at their dB values**. Describes the sample only and changes no verdict. *(Note: the positive control PASS verifies notebook 15 matches Task 7 **on the real lake**; it does not test placebo-only choices such as the size filter, search radius, or overlap. Also note non-overlapping outlines can still share outside controls via their `10 km` boxes.)* |
