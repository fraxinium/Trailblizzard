# FIX_IT — `02_Defrost`

Open verification items moved from `01_Trailblizz` or queued for **Defrost**:

- [x] **`FAKE_017` GIS overlap check (completed `2027-01-02`):** Overlaid the shifted target polygons against published inventories (see [REPORT.md](REPORT.md) §2 and [results/02_recn11_14_rule2_check.md](results/02_recn11_14_rule2_check.md)):
  - **Wilson et al. (2025)** (`10.5281/zenodo.16330564`): `156/156` outlines checked (`121` new + `35` existing) — `0` overlaps.
  - **Livingstone et al. (2022)** (`10.15131/shef.data.18094037.v1`): `773` points only (no polygons) — `not testable` under Rule 2.
  - **Feng et al. (2026)** `RecN1–14` (`10.5281/zenodo.18354195`): `RecN1–10` checked in `04_stage2_defrost_tests_a3.ipynb` (`0` overlaps); `RecN11–14` checked directly from Zenodo `18354195` (`687.8–1,064.2 km` edge distance).
  - **Result:** No trigger from the Wilson 2025 and Feng 2026 outlines; Livingstone 2022 `not testable` (points only). Excluding `Rec1-2`'s own Feng outline is documented as a judgement call.
