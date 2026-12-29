# Lab Notes

Log API differences, unexpected data quirks, Gate outcomes, and environment changes here.

## 2026-12-28
- Created `polar-discovery` repo scaffold (later renamed **`trailblizzard`**) following `polar_discovery_pipeline_v3_hybrid.md` (with `v2` science & gates).
- Verified key citations/DOIs prior to Phase 0: Humbert et al. 2018 (`10.1029/2017JF004591`), Diez et al. 2019 (`10.1029/2018JF004799`), Feng et al. 2026 (`10.5194/tc-20-2417-2026`), Wilson et al. 2025 (`10.5281/zenodo.16330564`), AWI 2014 (`10.1594/PANGAEA.894292`), BedMachine v4 (`10.5067/POJQI54A45HX`).
- Remaining `[verify]` items queued for `notebooks/01_phase0_audit.ipynb`: exact `xopr` collection names over Recovery, BAS ICEGRAV-2013 PASIN access, SlideRule ATL11 route, and per-product vertical datums.
- Reminder: Record Google AI Plus student storage renewal date here and plan final Zenodo export/backup before expiration.
- **Phase 0 live probe passed (Colab Python 3.13):**
  - `00_session_setup_and_resume_test.ipynb`: `PASS` (interrupted + resumed loss curve matches uninterrupted run exactly).
  - `xopr==0.5.0`: 50 total collections, 24 Antarctica collections. Both `2011_Antarctica_DC8` and `2012_Antarctica_DC8` confirmed present.
  - Verified `opr.query_frames` returns `geopandas.GeoDataFrame` with signature `(collections: list[str] = None, segment_paths: list[str] = None, geometry=None, date_range: tuple = None, properties: dict = {}, max_items: int = None, exclude_geometry: bool = False, search_kwargs: dict = {})`.
  - `REMA_PGC` (`https://stac.pgc.umn.edu/api/v1/`): OK (14 collections).
  - `ITS_LIVE` (`https://stac.itslive.cloud`): OK (3 collections: `itslive-cubes`, `itslive-granules`, `velocity-mosaics`).
  - Note: Colab `pip` warned about `pandas 3.1.2` vs `google-colab 2.2.3` and `cryptography 41.0.7` vs `bigframes`/`google-adk`; harmless for Phase 0 probes, monitor if `earthaccess`/`sliderule` needs pinning.
  - **`xopr 0.7.0` + `data.cresis.ku.edu` auth:** Server requires public basic auth (`oprdata` / `oprdata`) due to bot traffic (no personal account required).
  - Quick test on `['2011_Antarctica_DC8', '2012_Antarctica_DC8']` over Recovery AOI returned **218 frames** with columns: `['collection', 'geometry', 'properties', 'assets', 'bbox', 'id', 'links', 'stac_extensions', 'stac_version', 'type']`.
  - **Full Recovery inventory (`02_phase0_recovery_inventory.ipynb`):** 432 frames / 21,392 km across 7 collections.
    - **Drop 2 false-positive `2013_Antarctica_P3` frames** (`Data_20131126_01_011`, `Data_20131126_01_067`): antimeridian (`±180°`) bbox wrap from opposite side of Antarctica.
    - **Real Recovery coverage: 430 frames (~21,294 km)** across 6 DC8 seasons: `2009_Antarctica_DC8` (2 frames), `2011_Antarctica_DC8`, `2012_Antarctica_DC8` (narrowband `9.5 MHz` @ `193.9 MHz`) and `2014_Antarctica_DC8`, `2016_Antarctica_DC8`, `2018_Antarctica_DC8` (wideband `50 MHz` @ `190 MHz`).
    - Notable bonus: `2018_Antarctica_DC8` overlaps early ICESat-2 (reduces epoch mismatch for H1).
    - Notable QA previews: circular turn loops visible on `2016`/`2018` tracks (expected to trigger roll > 5° QA flag in Phase 1).
- **2026-12-29 Handoff (`ANTIGRAV_HANDOFF.md`) & G0 Conditional Go:**
  - Older hand-drawn AOI (`430 frames / 21,294 km`) is **superseded** (missed most Recovery lakes, included Slessor). Lake-outline search found **191 frames**; within 10 km of SF2018 lakes: **86 frames, 1,490 unique km, 115 crossovers, 2.33 GB measured**.
  - **Conditional Go narrowed to `Rec1-2` case study** (`Rec2` hidden by haze; `RecN2` very faint / supporting only; outside echo presence 65% misses 70% threshold; 3+ usable lakes not met).
  - **Rec1-2 echo presence (picked traces, peak > 6 dB above nearby noise):** 2011: 53%/47% (FA 0/1%); 2012: 75%/69% (FA 0/3%); 2014: 87%/78% (FA 4/8%); 2016: 81%/65% (FA 3/2%); 2018: 76%/60% (FA 0/6%); All: **76% inside / 65% outside** (~74% / ~50% counting unpicked as no echo). **NOT evidence of water** (thickness, roughness, surface scattering, attenuation uncontrolled).
  - **Resume-test rising "loss" (`0.015 → 0.107`) explained (Known Issue #5):** `00_session_setup_and_resume_test.ipynb` runs a pure Gaussian random walk (`w = w - 0.5 * randn`) from `w = 0`, not gradient descent on `||w||²`, so `sum(w²)` grows monotonically in expectation while still verifying exact RNG/checkpoint determinism.
  - **Pinned `xopr==0.7.0`** in `env/colab-notes.md` (Known Issue #6).
  - **Deferred:** No autoencoder, no 5-detector pipeline, no bulk download of all frames.
  - **Task 2 prep (`09_reproduce_rec1_2_g0.ipynb`, `1dfa163`):** Combined `04` + `05–08` into one standalone Colab CPU notebook with fixed map axis labels (`x` = Easting, `y` = Northing), cyan inside-lake radargram shading, auto `twtt` y-limit (no `45 µs` cutoff), `env/colab.lock` capture, and `ds.Data.dtype`/`attrs` unit inspection. Pending Colab execution.
  - **Small docs synced:** Updated `PREREGISTRATION.md` (added explicit G0 Conditional Go `Rec1-2` block + proposed physics analysis plan, pending operator approval), `README.md`, `CITATIONS.md`, and `config/recovery.yaml`.
