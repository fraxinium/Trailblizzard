# FIX_IT — `02_Defrost`

Open verification items moved from `01_Trailblizz` or queued for **Defrost**:

- [ ] **`FAKE_017` GIS overlap check:** Overlay the shifted `FAKE_017` polygon (`dx = −75 km, dy = +100 km` from `Rec1-2`, `EPSG:3031`; centroid **`−528,729.2, 944,317.6 m`**, WGS84 **`−80.06321°, −29.24473°`**, bounds **`x=[−554,132.7, −499,249.0], y=[932,141.2, 958,681.5]`**) against published lake outlines:
  - **Wilson et al. (2025)** (`10.5281/zenodo.16330564`)
  - **Livingstone et al. (2022)** (`10.15131/shef.data.18094037.v1`)
  - **Feng et al. (2026)** `RecN1–14` (`10.5281/zenodo.18354195`)
  - Record exact overlap area, bright-trace share (`≥ 3.0 dB` above controls), all-matched-inside-trace share, and nearest lake distance (per [PREREGISTRATION.md](PREREGISTRATION.md) Rule 2).
