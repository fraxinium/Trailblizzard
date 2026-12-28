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
