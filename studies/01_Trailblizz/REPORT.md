# Trailblizz — Case Study Report: Subglacial Lake `Rec1-2` (Recovery Glacier, East Antarctica)

**Start date:** 2026-12-28 | **End date:** 2026-12-31 (report written 2026-12-30)  
**Repository:** `fraxinium/Trailblizzard` (results baseline commit: `0ae9e7b`)  
**Target:** Active subglacial lake **`Rec1-2`** (`EPSG:3031`, area `574.3 km²`; `−2 km = 300.8 km²`, `+2 km = 874.5 km²`). Outline from Zenodo `18354195` (Feng et al., 2026); per H1, the outline is **not** treated as contemporaneous ground truth for `2011–2014` radar.  
**Data:** Operation IceBridge / CReSIS DC-8 radar (`xopr==0.7.0`, `ds.Data` linear `float32` echo power) across five analysed seasons: narrowband `9.5 MHz` bandwidth (`193.9 MHz` centre; `2011`, `2012`) and wideband `50 MHz` bandwidth (`190 MHz` centre; `2014`, `2016`, `2018`), plus surface-height time series from Zenodo `18354195` (v3, Open; supersedes v1 Restricted `15494993`).  
**Scope:** Gate G0 Conditional Go narrowed the project to a single-lake, physics-based case study of `Rec1-2` (`Rec2` set aside; `RecN2` supporting only). Deferred work (autoencoder, 5-detector pipeline, bulk downloads) was not started.

---

## Executive Verdict

**`Rec1-2` shows a brighter radar bed echo than thickness- and noise-matched surrounding ice in the point estimates of all five seasons (`+3.68` to `+6.02 dB`), with `2018`'s 95% confidence interval crossing zero (`null`). However, this project cannot claim subglacial water—nor even that `Rec1-2` is unusually bright compared with ordinary non-lake bed.**

- **Gate G2 (calibration):** **Not testable** within any single season (`n < 30` crossovers). Between-season crossovers show large offsets (`+12.12 dB` for `2012 − 2011`, ~`16×` linear power; `+4.31` to `+5.95 dB` involving `2018`, ~`2.7–3.9×`). Because those pairs are `not testable` (`n = 10–11 < 30`), they strongly indicate—but do not confirm—large uncalibrated offsets; cross-season power comparisons remain disallowed.
- **Amended Task 7 (matched bed echo strength):** 4 of 5 seasons are statistically brighter (`2011`, `2012`, `2014`, `2016`), and **`2018` is `null`**. All 5 seasons show a monotonic outline gradient (`−2 km > 0 km > +2 km`).
- **Fake-lake placebo test:** **Not testable** in all 5 seasons (`N = 18, 4, 3, 2, 4`; largest non-overlapping sets `= 9, 2, 3, 1, 2`; required `N ≥ 19`). The real-lake positive control **passed** in every season. *(This confirms notebook equivalence between `13` and `15` on the real lake only, not placebo-only design choices such as the size filter, search radius, or grid overlap.)*
- **Task 8 (abruptness, slope, roll, hydraulic potential):** **Not started** (entry condition not met).
- **Valid matched injection test:** **Skipped** by operator decision after both G2 and placebo returned `not testable`.

Every reported difference below is an **uncalibrated candidate**, never a proven detection of water.

---

## 1. Data, Setup & Pre-Strength Checks

| Step / Notebook | Result | Key Numbers & Notes |
|---|---|---|
| **G0 Audit (`04–08`)** | Conditional Go | `Rec1-2` echo presence at picked points: **`76%` inside / `65%` outside** (threshold `70%`). Original aim of 3+ usable lakes not met. |
| **Task 2 (`09`) — Reproduction** | **PASS** | `36` frames within `10 km` (`2011`: 9, `2012`: 7, `2014`: 7, `2016`: 7, `2018`: 6). Reproduced G0 within `±0.5 pp` (`75.6%` in / `65.0%` out). Confirmed `ds.Data` is linear `float32` radar echo power (`10 * log10` exact). |
| **Task 3 (`10`) — Threshold & Window Sensitivity** | **PASS** | Primary locked at `THR = 6.0 dB`, `W = 0.50 µs`, `GAP = 2.0 µs`, with `assert gap > 2 * w`. In aggregate, `3 / 6 / 10 dB` keep a positive gap (`+3.1`, `+10.6`, `+13.7 pp`), **but `2012` flips negative at `3.0 dB` (`84.9%` in vs `87.4%` out, `−2.5 pp`)**. At the primary `6.0 dB` setting, outside false alarms are `2.65×` inside (`4.5%` vs `1.7%`); across `3 / 6 / 10 dB` the ratio spans `2.06×` to `6.50×`. |
| **Task 5 (`11`) — Hand-Check (`100` traces)** | **PASS** *(caveats)* | Human labels: `74 good_bed`, `14 no_echo`, `10 unclear`, `2 bad_pick`. `echo_seen=True` precision **`96.0%`** (`48/50`, `0` `no_echo`); clear-cut `κ = 0.370`. Tested pick quality and detector precision—**not** the Gate G1 artefact-flag gate (precision and recall `≥ 0.9`). **Caveats:** thumbnails displayed inside/outside labels (not fully blind), and `64.9%` sensitivity is not population-level (50/50 stratified sampling on `echo_seen`). Flagged **`Data_20181018_01_010`** (`6` of `14` `no_echo` traces, `0/7` `good_bed`) and **`Data_20141108_04_032`** (both `echo_seen=True` non-`good_bed` traces, `#48` & `#87`). |
| **Task 6 (`12`) — Height Series (Zenodo `18354195`)** | **PASS** *(units inferred `m`)* | ATM (`5` pts, `2011.82–2018.80`) aligns within `≤ 0.03 yr` of every radar season: `2011` (`3.93`), `2012` (`3.48`, lowering), `2014` (`2.32`, ATM low-stand), `2016` (`2.45`), `2018` (`2.85`, refill). ICESat ends `2009.76`, before the analysed radar seasons (`2011–2018`); ICESat-2 starts `2018.79` (overlaps `2018` only, `~0.26` offset below ATM). Headerless `[decimal_year, dz]` CSV verified; no `README.txt` inside the archive. |

---

## 2. Gate G2 — Reflectivity & Bed-Elevation Crossovers (`14_gate_g2_crossovers.ipynb`)

**Query:** `50 km` box around `Rec1-2` (`94` frames, `11` flights, `180,099` traces; `36,195` unpicked = `20.1%`; `0` failed). Same-band, contiguous `500 m` segments; intersections inside `Rec1-2 + 2 km` excluded (`38` excluded, `117` kept). Primary radius `100 m` (`≥ 30` both-detected intersections required; `|bias| ≤ 3 dB`, `|bed diff| ≤ 50 m`). Vertical datum confirmed identical across all five seasons: WGS84 `height_above_reference_ellipsoid` (`m`).

### Within-Season (`100 m` primary)

| Season (Band) | `n_total` | `n_both_det` | `n_one_sided` | `n_lost_unpicked` | Med. Angle | Med. Signed (dB) | Med. Abs. Bed Diff (m) | Status (`l1` fail?) |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| `2011 (9.5 MHz)` | 15 | 11 | 1 | 3 | `50.6°` | `−0.64` | `14.1` | **`not testable`** (`False`) |
| `2012 (9.5 MHz)` | 0 | 0 | 0 | 0 | — | — | — | **`not testable`** (`False`) |
| `2014 (50 MHz)` | 2 | 2 | 0 | 0 | `56.8°` | `+0.42` | `5.1` | **`not testable`** (`False`) |
| `2016 (50 MHz)` | 0 | 0 | 0 | 0 | — | — | — | **`not testable`** (`False`) |
| `2018 (50 MHz)` | 0 | 0 | 0 | 0 | — | — | — | **`not testable`** (`False`) |

All revised per-flight `(l1)` checks are also `not testable` (`n = 1–7`). Note that `2011` and `2014` combine multiple flights (`4` and `2` dates respectively in G2); no dedicated within-flight gain check was run, and `Data_20111020_02` showed `−5.08 dB` on `n = 2` in G2. Under rule `(l2)`, **no seasons may be pooled**.

### Between-Season (`100 m` primary; `250 m` sensitivity noted)

| Pair (Band) | `n_both_det` | Med. Angle | Med. Signed (dB) | Med. Abs. Bed Diff (m) | Status | `250 m` Sensitivity |
|---|---:|---:|---:|---:|---|---|
| `2016 − 2014 (50 MHz)` | 32 | **`0.7°`** | `+2.25` | `6.0` | **`pass`** *(nearly parallel tracks)* | `n=35`, `+2.51 dB`, `5.7 m` |
| `2018 − 2014 (50 MHz)` | 11 | `61.6°` | **`+5.95`** | `14.3` | `not testable` | `n=12`, `+4.20 dB` |
| `2018 − 2016 (50 MHz)` | 10 | `50.8°` | **`+4.31`** | `16.9` | `not testable` | `n=11`, `+3.43 dB` |
| `2012 − 2011 (9.5 MHz)` | 11 | `54.2°` | **`+12.12`** | `23.7` | `not testable` | `n=13`, `+11.38 dB` |

**Implication:** Even where picks agree to `~6–24 m`, cross-season power offsets reach **`+4.3` to `+12.1 dB`**—comparable to or larger than the `Rec1-2` signal (`n = 10–11`, `not testable`, so indicative rather than confirmed). Cross-season power comparisons remain disallowed.

---

## 3. Amended Task 7 — Matched Bed Echo Strength (`13_task7_bed_strength.ipynb`, `1df2415`)

**Setup:** `36` frames (`46,527` total traces, `0` failed). Within-season matching on ice thickness (`150 m` caliper) and near-surface noise (`3 dB` caliper, `2–4 µs` below surface), `GAP = 2.0 µs`, `THR = 6.0 dB`, `N_a = 12 dB/km`, missing echoes censored at `noise + 6 dB`. Uncertainty via two-sided `2 km` block bootstrap (`B = 2000`) resampling inside and outside blocks independently. The bootstrap self-test passed (a constant `4.0 dB` synthetic offset returned `4.0 dB` with a zero-width CI). **No pooled rows** per rule `(l2)`.

### Primary Comparison (`0 km` outline, main row keeps other-lake controls)

| Season (Band) | `n_matched` | `uniq_out` | `max_reuse` | Blocks (in/out) | Cens. (in/out) | `ΔP` (dB) | 95% CI (dB) | `p` (2-sided) | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `2011 (9.5 MHz)` | 3,097 | 1,252 | 28 | `53 / 59` | `38.3% / 51.1%` | **`+3.68`** | `[+1.36, +6.06]` | `0.001` | `sig` |
| `2012 (9.5 MHz)` | 1,713 | 471 | 73 | `26 / 27` | `21.3% / 32.7%` | **`+4.98`** | `[+1.33, +8.10]` | `0.009` | `sig` |
| `2014 (50 MHz)` | 4,908 | 1,431 | 69 | `40 / 43` | `5.3% / 3.9%` | **`+6.02`** | `[+2.08, +9.97]` | `0.002` | `sig` |
| `2016 (50 MHz)` | 3,345 | 728 | **193** | `28 / 28` | `11.4% / 16.3%` | **`+5.05`** | `[+1.41, +7.78]` | `0.014` | `sig` |
| **`2018 (50 MHz)`** | 5,231 | 1,074 | **109** | `43 / 23` | `9.5% / 6.7%` | **`+4.37`** | `[−0.29, +8.85]` | `0.056` | **`null`** |

- **Bootstrap note (`2018` `p = 0.056` vs `0.074`):** A single `np.random.default_rng(RNG_SEED)` stream in `13_task7_bed_strength.ipynb` is reused sequentially across calls (`B = 2000`), so the `2018` primary run gives `p = 0.056` while the threshold sweep at the same `THR = 6 dB` gives `p = 0.074` (other seasons shift by `0.001–0.004` similarly). Both are `null`.
- **Other-lake controls (`10 km` box):** Only `69 / 20,767` (`0.33%`) picked outside traces fell in another outline (all `2011 Rec1-1`). Excluding them shifts `2011` by `−0.01 dB` and all other seasons by `0.00 dB`.
- **Asymmetric unpicked dropout:** Outside traces dropped far more often than inside (`2011`: `20.2%` vs `8.3%`; `2012`: `30.3%` vs `1.1%`; `2014`: `17.6%` vs `0.4%`; `2016`: `27.1%` vs `2.4%`; `2018`: `33.8%` vs `5.8%`).
- **Sensitivity checks:** Varying `N_a ∈ {8, 16} dB/km`, `GAP = 3.0 µs`, `THR ∈ {3, 6, 10} dB`, `−6 dB` censoring penalty, or excluding Task 5 flagged frames (`2014`: `+7.65 dB` `sig`; `2018`: `+4.05 dB` `null`) leaves every season's verdict unchanged.
- **Outline buffer gradient (`−2 km > 0 km > +2 km` in 5/5 seasons, Lindzey et al. 2020 check):**
  - `2011`: `+7.49 (sig)` → `+3.68 (sig)` → `+2.82 (sig)`
  - `2012`: `+7.13 (sig)` → `+4.98 (sig)` → `+1.25 (null, p=0.488)`
  - `2014`: `+7.57 (sig)` → `+6.02 (sig)` → `+5.05 (sig)`
  - `2016`: `+6.60 (sig)` → `+5.05 (sig)` → `+2.64 (null, p=0.268)`
  - `2018`: `+5.80 (sig, p=0.006)` → `+4.37 (null)` → `+3.88 (null, p=0.209)`

**Why brightness cannot prove water (not ruled out):**
1. **Bed roughness or smoothness:** A smoother bed in a flat basin can return a brighter echo even if frozen or dry.
2. **Englacial temperature and attenuation:** Thickness matching does not match column temperature, and modelled attenuation rates are highly uncertain.
3. **Platform and surface effects:** Aircraft roll, surface scattering, and uncalibrated antenna/receiver gain differences remain uncontrolled.
4. **Bandwidth tangled with lake stage:** `9.5 MHz` seasons (`2011–2012`) coincide with lake lowering, while `50 MHz` seasons (`2014–2018`) span the low-stand and modest refill.
5. **Specularity:** Echo abruptness must not be read as specularity, because multi-aperture focusing products are not confirmed.

---

## 4. Fake-Lake Placebo Test (`15_placebo_fake_lakes.ipynb`, `f530c29` / `0ae9e7b`)

`61` of `80` non-zero shifts on a `25 km` grid (`[−100, +100] km`; `19` rejected for touching real lakes `+ 2 km`); `52` crossed by radar across `221` frames (`342,466` picked non-lake traces, `0` failed). Required sample size: `N ≥ 19` qualifying fake lakes per season.

- **Positive control (real `Rec1-2` through notebook `15`):** **PASS** in all 5 seasons (`2011`: `n=3097, +3.677 dB`; `2012`: `n=1713, +4.975 dB`; `2014`: `n=4908, +6.018 dB`; `2016`: `n=3345, +5.052 dB`; `2018`: `n=5231, +4.373 dB` — exact match to Task 7 within `≤ 0.005 dB`). *(Caveat: confirms equivalence on the real lake only, not placebo-only design choices.)*

| Season (Band) | Real `ΔP` (dB) | `N_qual` (Separate*) | Fake Med. (dB) | Max `\|fake Δ\|` (dB) | `\|Δ\| ≥ \|real\|` (Separate*) | `p_abs` | Verdict |
|---|---:|---:|---:|---:|---:|---:|---|
| `2011 (9.5 MHz)` | `+3.68` | `18` (`9`) | `−0.21` | `6.13` | `4` (`3`) | `0.2632` | **`not testable`** (`N<19`) |
| `2012 (9.5 MHz)` | `+4.98` | `4` (`2`) | `−0.19` | `6.83` | `1` (`1`) | `0.4000` | **`not testable`** (`N<19`) |
| `2014 (50 MHz)` | `+6.02` | `3` (`3`) | `+0.19` | `1.29` | `0` (`0`) | `0.2500` | **`not testable`** (`N<19`) |
| `2016 (50 MHz)` | `+5.05` | `2` (`1`) | `−0.21` | `1.34` | `0` (`0`) | `0.3333` | **`not testable`** (`N<19`) |
| `2018 (50 MHz)` | `+4.37` | `4` (`2`) | **`+3.05`** (`N=4`) | `7.52` | `1` (`1`) | `0.4000` | **`not testable`** (`N<19`) |

*\*Largest non-overlapping outline set chosen without looking at dB values (rule `24acd6e`). Non-overlapping outlines can still share outside controls via their `10 km` boxes, so these counts are optimistic.*

- **Notable non-lake extremes & geographic context:** Placebo extremes (`+7.52 dB` and `−6.83 dB`) are **as large as or larger than** `Rec1-2`'s real effect (`+3.68` to `+6.02 dB`), showing that ordinary bed can swing as much as the lake signal even at `N < 19`. `FAKE_017` (`dx=−75, dy=+100 km`) reached **`+7.52 dB` (`2018`)** and **`+5.64 dB` (`2011`)**—an exploratory lead picked from 52 placebos, not a finding. Visually in Google Earth, the shift crosses the **Shackleton Range**: `Rec1-2` (`~81.20° S, 28.23° W`) sits on the smooth interior plain south of the range (Recovery side), whereas `FAKE_017` (`~80.07° S, 29.23° W`) sits on the northern flank near exposed rock and flow-lined ice (Slessor side)—a different glaciological and bedrock setting. No known named lake or published radar anomaly sits directly there (`Slessor1` is `~80–98 km` ENE; follow-up GIS overlap check tracked in `studies/02_Defrost`). `FAKE_013` reached `+5.63 dB` (`2011`). By contrast, `FAKE_011` (`−6.83 dB`, `2012`) and `FAKE_024` (`−6.13 dB`, `2011`) are **dimmer** outliers counted toward `p_abs` only because the test is two-sided; in `2012`, no fake lake was brighter than `Rec1-2`.
- **Grid-widening decision:** Not recommended (`2011` would require ~99 qualifying placebos *assuming zero new exceedances* to reach `p = 0.05`). No thresholds were lowered.

---

## 5. Invalidated, Skipped & Open Items

- **Superseded Task 7 first run (invalidated, retained in `Auxiliary-Notebook.md`):** Pooled cross-season matching (`+4.32` / `+5.60 dB`) and the unmatched synthetic injection curve were retired in `PREREGISTRATION.md` (`9aa8133`).
- **Valid matched injection test:** **Skipped** by operator decision (cannot resolve `not testable` G2 or placebo verdicts).
- **Task 8 (abruptness, slope, roll, hydraulic potential):** **Not started** (entry condition not met).
- **Gate G1 QA:** Not formally closed.
- **Placebo-only caveats logged in `PREREGISTRATION.md`:** `25 km` grid overlaps `~55 km` lake width; `135 km` search radius vs `~141.4 km` corner shift; code-only `n_out ≥ 100` filter; size filter uses picked `n_in_fake ≥ 0.5 × real_n_in_total` (matching `n_in_total`, not `n_matched`).
- **Minor checks closed:**
  - `2009–2010` frame check near `Rec1-2` (addendum `i`): **`0` frames within `10 km`** (`2009_Antarctica_DC8`: `0`, `2010_Antarctica_DC8`: `0`).
  - Task 3 (`20,775`) vs Task 7 (`20,767`) picked outside trace count (`8`-trace difference): Task 3 checks `np.isfinite(pick)` (bed pick only), whereas Task 7 also requires a surface pick (`np.isfinite(ts)`) and `tb > ts + 5.0 µs` to compute ice thickness `h_ice`.
  - Zenodo `18354195` `.dat` schema verified (`[decimal_year, dz]`, headerless CSV; no `README.txt` inside the archive, units inferred `m`).
  - Literature overlap check completed (2026-12-30); `Fricker et al. (2014)` Fig. 5 mapping verified (`a: Rec3 / track 305`, `b: Rec2 / track 285`, `c: Rec1 / track 1297`). `Humbert et al. (2018)` contains no `R1` radargram, reflection coefficient, classification score, or dB value.
  - All `12` `.ipynb` notebooks (`00–15`) now include embedded Colab outputs in the repository.

---

## 6. Context & References

**Scope vs. prior work:** **Fricker et al. (2014)** already inspected three IceBridge radar profiles (`2011–2012`) crossing `Rec1` and reported `2–3 km` brighter, flatter bed segments. To our knowledge, no exact prior match was found for a multi-season (`2011–2018`) thickness- and noise-matched, censored (`noise + 6 dB`), block-bootstrapped, G2 crossover-checked, and placebo-tested bed-echo strength test of **`Rec1-2`** specifically *(Google Scholar citation graphs and gated theses not exhaustively searched)*.

- **Feng et al. (2026)**, *The Cryosphere* 20(4), 2417–2437 (`10.5194/tc-20-2417-2026`) — splits `Rec1` into `Rec1-1` / `Rec1-2`; uses IceBridge **ATM** (`ILATM2`), ICESat, and ICESat-2 altimetry (not radar reflectivity). Dataset: Zenodo **`10.5281/zenodo.18354195`** (v3, Open; supersedes v1 Restricted `15494993`).
- **Fricker et al. (2014)**, *Journal of Glaciology* 60(223), 1015–1030 (`10.3189/2014JoG14J063`) — three `2011–2012` IceBridge radar profiles crossing lower Recovery lakes (`2–3 km` brighter, flatter bed segments; Fig. 5a: track 305 `Rec3`, Fig. 5b: track 285 `Rec2`, Fig. 5c: track 1297 `Rec1`).
- **Humbert et al. (2018)**, *JGR: Earth Surface* 123, 2802–2826 (`10.1029/2017JF004591`) — Recovery AWI RES study (`LA`–`LD`, `R8`; maps `R1`/`R7`/`R10` as altimetry sites only; no `R1` radargram, basal reflection coefficient, PPC/relative power score, or dB value reported).
- **Diez et al. (2019)**, *JGR: Earth Surface* 124(2), 287–304 (`10.1029/2018JF004799`) — patchy water hypothesis (upstream Recovery Lakes A–D, `150 MHz` PASIN).
- **Lindzey et al. (2020)**, *The Cryosphere* 14, 2217–2233 (`10.5194/tc-14-2217-2020`) — David Glacier outline misfit & hydraulic-potential context motivating the `−2 km / +2 km` outline buffer check.
- **Hills et al. (2024)**, *GRL* 51(13), e2024GL109248 (`10.1029/2024GL109248`) — reported `−10.4 dB` mean relative reflectivity over Whillans active lakes using **MCoRDS4 (`150–450 MHz`, `f_c = 300 MHz`, Basler BT-67)** (different observable, frequency, and setting), so a brighter `Rec1-2` bed echo does not contradict those findings and is not on its own evidence of water.
- **Siegfried & Fricker (2018)** (`SF2018`), *Annals of Glaciology* 59(76pt1), 42–55 (`10.1017/aog.2017.36`) — active-lake inventory (notes no new CryoSat-2 height-change anomalies over `Rec1`).

---

## 7. Key Audit Trail (Git Commits on `main`)

- `5b1fa81` — G0 Conditional Go & notebooks `04–08`
- `673e488` / `4af3da9` — Tasks 2 & 3 PASS
- `9f291c9` — Task 4 preregistration frozen (`PREREGISTRATION.md`)
- `7a9a5ce` / `1c2f02a` — Tasks 5 & 6 PASS
- `b4a2e5f` — Superseded initial Task 7 run (retained in `Auxiliary-Notebook.md` for auditability)
- `9aa8133` / `654b27e` / `567790e` / `a58e3a7` — Post-Task-7 amendments, addendum `(f–k)`, Gate G2 rules `(l, l1, l2)`
- `7c66191` / `e610dc1` — Gate G2 box widened `10 → 50 km` & `50 km` results (`not testable` within-season; cross-season offsets)
- `1df2415` / `43000d8` — Amended Task 7 (`13_task7_bed_strength.ipynb`) & logged results
- `151f5eb` / `19a2108` — Fake-lake placebo (`15_placebo_fake_lakes.ipynb`) & logged results
- `f530c29` / `c022d37` — Positive control added & PASS
- `24acd6e` / `d7725e1` / `cf94292` / `0ae9e7b` — Non-overlapping placebo count rule, counts & notebook cell
- `51e1eaa` — Initial `REPORT.md` (corrected in the follow-up commit)
