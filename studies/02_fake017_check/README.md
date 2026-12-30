# Study 02 — `FAKE_017` Check (Track A)

**Status:** Planned (not started)  
**Parent hub:** [Trailblizzard](../../README.md)  
**Origin:** Extreme placebo patch flagged in [`01_rec1-2`](../01_rec1-2/REPORT.md) (`dx = −75 km, dy = +100 km` from `Rec1-2`, `~80.07° S, 29.23° W`; `+7.52 dB` in `2018`, `+5.64 dB` in `2011`).

## Goal (Cheap Check, No New Downloads)

Determine whether `FAKE_017` overlaps a previously mapped subglacial lake before spending any radar compute:

1. Intersect the `FAKE_017` polygon against local shapefiles already available:
   - **Wilson et al. (2025)** (`10.1038/s41467-025-63773-9`)
   - **Livingstone et al. (2022)** (`10.15131/shef.data.18094037.v1`)
   - **Feng et al. (2026)** `RecN1–RecN14` (Zenodo `18354195`)
2. **Decision rule:**
   - If it overlaps a mapped lake → log and close the lead.
   - If not → record as an exploratory non-lake extreme within the 52-placebo context (noting it sits on the **Slessor flank across the Shackleton Range** from `Rec1-2`, a different bedrock and ice-flow regime).

Do **not** expand into a full radar study without a fresh preregistration.
