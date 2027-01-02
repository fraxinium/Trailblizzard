# Defrost: `FAKE_017` Check and Pipeline Stress Test

**Study:** `02_Defrost` (Trailblizzard follow-up) · **Baseline:** `01_Trailblizz` (`v1.1-Trailblizz`, official frozen)  
**Status:** **Completed (`2027-01-02`, exploratory)** — final findings in [REPORT.md](REPORT.md); rules frozen beforehand in [PREREGISTRATION.md](PREREGISTRATION.md).  
**Nature:** Exploratory (target chosen after seeing `01_Trailblizz` placebo extremes). Does **not** try to prove subglacial water.

---

## Goals

1. Find out what makes `FAKE_017` bright, or show that we cannot tell.
2. Stress-test the pipeline: what drives the biggest bright and dim placebo outliers (`FAKE_017`, `FAKE_011`, `FAKE_013`, `FAKE_024`)? Because these are picked after the fact, this gives **no** false-alarm rate.
3. Check whether the `Rec1-2` result depends on one flight or one direction/side.
4. Decide the next route (after a coverage screen and matched injection test).

---

## Baseline Carried Over (`v1.1-Trailblizz`)

- `Rec1-2`: brighter in `2011`, `2012`, `2014`, `2016` (`+3.68` to `+6.02 dB`); `null` in `2018` (`+4.37 dB`, `p = 0.056`). Uncalibrated candidate, no water claimed.
- `Rec1-2` outline: `574.3 km²`, Zenodo `18354195` v3 (Feng et al., 2026; headerless `[decimal_year, dz]` `.dat` series, units inferred `m`).
- Gradient `−2 km > 0 km > +2 km` in all 5 seasons.
- Unpicked dropout uneven: `17.6–33.8%` outside vs `0.4–8.3%` inside.
- G2 within season (`0–11` crossovers; `30` needed) and placebo test (`2–18` placebos; `19` needed): `not testable`. Between-season offsets reach `+12.12 dB`.
- `FAKE_017` (`dx = −75 km, dy = +100 km`): `+5.64 dB` (`2011`), `+7.52 dB` (`2018`). Other extremes: `FAKE_011` `−6.83 dB` (`2012`), `FAKE_024` `−6.13 dB` (`2011`), `FAKE_013` `+5.63 dB` (`2011`).
- Completed from the original draft checklist:
  - [x] G2 `2016 − 2014` overlap resolved (`n_total = 47`: `32` both-det, `5` one-sided, `10` pure `n_lost_unpicked`, `2` overlapping `one_sided` → `n_unpicked_involved = 12`).
  - [x] `2018` p-values (`0.056` vs `0.074`) explained (sequential RNG stream reuse in notebook `13`).
  - [x] `2009–2010` DC-8 frames near `Rec1-2` checked (`0` frames within `10 km`).
  - [x] Humbert (2018) and Fricker (2014) Fig. 5 mapping verified.
  - [x] Saved Colab outputs embedded in all 12 notebooks (`00–15`).
  - [x] Official release tagged `v1.1-Trailblizz`.

---

## Steps

1. **Baseline frozen** — Complete (`v1.1-Trailblizz`, `9a9209f`; official metadata updated).
2. **Locate `FAKE_017`** — Complete (`EPSG:3031` centroid `−528,729.2, 944,317.6 m`; WGS84 `−80.06321°, −29.24473°`; bounds `x=[−554,132.7, −499,249.0]`, `y=[932,141.2, 958,681.5]`).
3. **Freeze the rules** — Complete ([PREREGISTRATION.md](PREREGISTRATION.md): `M = 3.0 dB` + `2.0 dB` sensitivity, dual `25%` + enrichment overlap rule, `±45°` along-/across-flow sectors, `100`-trace / `5`-block floors per sector).
4. **Map check** — Complete ([results/01_stage1_map_check.md](results/01_stage1_map_check.md), [results/02_recn11_14_rule2_check.md](results/02_recn11_14_rule2_check.md); Wilson 2025 `156/156` & Feng 2026 `RecN1–14` checked with `0` triggers; Livingstone 2022 `not testable`, points only; NSIDC-0484 v2 velocities verified).
5. **Coverage check** — Complete (`notebooks/01_stage1_coverage_audit.ipynb`; DC-8 flights across all 5 targets).
6. **Data tests** — Complete (`03_stage2_defrost_tests.ipynb` A2 primary, `04_stage2_defrost_tests_a3.ipynb` A3 secondary, `05_radargram_inspection.ipynb` exploratory roll/noise/terrain checks under [RADARGRAM_CRITERIA.md](RADARGRAM_CRITERIA.md)).
7. **Write the outcome** — Complete ([REPORT.md](REPORT.md); framed as method-and-limits — route decision deferred until Step 8 and Slessor coverage screen).
8. **Separate add-on (open):** matched injection test on `Rec1-2` for smallest detectable difference, followed by the Slessor coverage screen.

*Time box for Steps 4–6:* ~1 working day. Extend only by recording why.

---

## Failure Routes

| Failure | Route |
| --- | --- |
| No polygon available | Rebuild from published source; label location work provisional until then |
| Too little coverage of `FAKE_017` | Record `not testable` and go to the coverage screen |
| Known lake explains it | Close the target; consider as a positive example after checking its dates |
| Flight or side explains it | Add same-flight and sector controls to the pipeline; re-run `Rec1-2` under a new preregistration in a new folder, leaving `01_Trailblizz` (`v1.1-Trailblizz`) untouched |
| `Rec1-2` also collapses | Report openly and reframe as a method and limits study |
| Stays bright | Preregister as its own target and confirm with unseen data |
| Paper or dataset inaccessible | Mark as unverified and do not rest a conclusion on it |

---

## Choosing the Next Route

Before measuring any brightness, screen candidate lakes for coverage: **`≥ 30` within-season crossovers** (50 km box) and **`≥ 19` qualifying placebos**.

- **Next follow-up study:** if a new candidate lake passes the coverage screen and its basin and data are confirmed (for example, Slessor Glacier targets such as `Slessor1/2/3` and Wilson 2025 lakes, Rippin et al. 2006 `STN` dropout audit, ICESat-2 height record for `Slessor2`/`Slessor3`).
- **Fallback:** a better-covered target elsewhere, or a methods-and-limits paper, if the candidate region fails the screen.

If nothing passes, publish the `Rec1-2` sensitivity study and state what data would be needed.

---

## Papers to Open and Verify Before Citing

Search by coordinates (`FAKE_017` is an internal label and will not appear in papers). Check existing verified entries in [CITATIONS.md](../../CITATIONS.md) first.

- **Already verified in `CITATIONS.md`:** Wilson et al. 2025 (`10.1038/s41467-025-63773-9`), Livingstone et al. 2022 (`10.1038/s43017-021-00246-9`), Siegfried & Fricker 2018 (`10.1017/aog.2017.36`), Feng et al. 2026 (`10.5194/tc-20-2417-2026`), Fricker et al. 2014 (`10.3189/2014JoG14J063`), Humbert et al. 2018 (`10.1029/2017JF004591`), Hills et al. 2024 (`10.1029/2024GL109248`), Lindzey et al. 2020 (`10.5194/tc-14-2217-2020`).
- **Verified in `02_Defrost` desk check (`2027-01-01`, see [results/01_stage1_map_check.md](results/01_stage1_map_check.md)):** Diez et al. 2018 (`10.1002/2017GL076601`), Diez et al. 2019 (`10.1029/2018JF004799`), Li, Lu & Siegert 2020 (`10.3389/feart.2020.00294`), Rippin et al. 2006 (`10.3189/172756506781828467`), Shepherd, Bamber & Ferraccioli 2006 (`10.1016/j.epsl.2006.01.068`), Fan et al. 2022 (`10.3390/rs14040898`, *corrected from "Ma et al. 2022"* — Ma is 4th author). *(Full text still to open before resting any specific numeric claim on them.)*

---

## Cross-Field Methods Considered

| Borrowed from | Method | Question it helps with | Catch | Status in `02_Defrost` |
| --- | --- | --- | --- | --- |
| Satellite calibration | Stable reference targets (surface or internal layers) | Is it a gain difference? | Surface may saturate; layers may not be stable | **Not run (deferred)** — `02_Defrost` checked `noise_db`/`surf_noise_db` steps and 2018 `Roll` instead |
| Planetary radar | Split echoes into coherent and scattered parts | Smooth or rough bed? | Needs checked amplitude statistics | **Not run (deferred)** — outside `02_Defrost`'s preregistered scope; requires amplitude-distribution checks |
| Planetary radar | Thin-layer interference | Could layering brighten the bed? | Seasons differ in more than bandwidth | **Not run (deferred)** — confounded across seasons (bandwidth & system differences) |
| Geostatistics | Placebos restricted to one geological setting | Is the null fair? | Fewer placebos | **Not run (deferred)** — `02_Defrost` reused the 4 `01_Trailblizz` extreme placebos directly |
| Seismology | Reflection polarity | Water or rock? | Likely no usable phase or seismic data here | **Not run (deferred)** — requires phase-preserving or seismic data not loaded here |
