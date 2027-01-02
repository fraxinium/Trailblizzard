# Stage 1 — Map & Literature Desk Check (`FAKE_017`, `−80.063°S, −29.245°W`)

**Date:** `2027-01-01` · **Stage:** 1 of 2 (before any new brightness test)  
**Target:** `FAKE_017` (`EPSG:3031` centroid `−528,729.2, 944,317.6 m`; WGS84 `−80.06321°, −29.24473°`; bounds `x=[−554,132.7, −499,249.0]`, `y=[932,141.2, 958,681.5]`; area `574.30 km²`).  
**Note:** `FAKE_017` is an internal label and does not appear in published literature; all searches used coordinates and regional geography (Shackleton Range / Slessor–Recovery / Coats Land).

---

## 1. Great-Circle Distances from `FAKE_017` Centroid

| Feature | Centroid (`WGS84`) | Distance from `FAKE_017` | Status |
| --- | --- | ---: | --- |
| **`Rec1-2`** | `−81.19487°, −28.25321°` | `127.1 km` (S) | Reference target (`01_Trailblizz`) |
| **`Slessor1`** *(Smith et al. inventory)* | `−80.037°, −25.272°` | **`76.4 km` (E)** | Outside `50 km` centroid search radius; **check polygon edge distance in GIS** |
| **`Slessor2`** | `−79.836°, −21.563°` | `151.1 km` (E) | Outside `50 km` |
| **`Slessor3`** | `−79.924°, −21.360°` | `153.0 km` (E) | Outside `50 km` |

*Still required in GIS (`FIX_IT.md`):* exact polygon-to-polygon overlap and nearest-edge distance against **Wilson et al. (2025)** (`10.5281/zenodo.16330564`), **Livingstone et al. (2022)** (`10.15131/shef.data.18094037.v1`), and **Feng et al. (2026)** `RecN1–14` (`10.5281/zenodo.18354195`).

---

## 2. Regional Setting & Available Surveys (Literature Desk Check)

- **Geography / Basin:** Sits near the western end of the **Shackleton Range**, between **Slessor Glacier** (north) and **Recovery Glacier** (south), in Coats Land overlooking the Filchner Ice Shelf / Weddell Sea sector. Exact drainage-basin assignment (Slessor vs Recovery) must be confirmed on a basin mask/DEM.
- **Radar surveys known to cover the Slessor / Shackleton / Recovery sector:**
  - **BAS 2001/02 Coats Land campaign** (~`5,000` line-km airborne RES + aeromagnetics over Slessor Glacier tributaries; Rippin et al., 2006; Shepherd et al., 2006).
  - **ICEGRAV 2012/13** (DTU Space / BAS / UTIG airborne radar, gravity, and magnetics across Recovery / Slessor / Bailey; Diez et al., 2018; 2019).
  - **Operation IceBridge / CReSIS DC-8** (`2011–2018`, queried in Colab for exact coverage over `FAKE_017` and the other 4 targets).
- **Geology / bed-control context (must be checked locally at `FAKE_017` in Stage 1 GIS):**
  - **Rippin et al. (2006):** smooth bed in Slessor Tributary North (`STN`) vs rougher beds in `STC`/`STS` and inter-tributary zones.
  - **Shepherd et al. (2006):** aeromagnetics + radar reveal fault structures parallel to the Shackleton Range and a thick sedimentary basin beneath northern Slessor.
  - **Diez et al. (2018, 2019):** basal topography, sedimentary basins, and patchy subglacial lakes control fast flow in Recovery/Slessor/Bailey.
- **Still pending in GIS / Colab (cannot be done from literature alone):**
  1. Exact overlay with Wilson 2025, Livingstone 2022, and Feng 2026 `RecN1–14` (`FIX_IT.md`).
  2. Ice-velocity vector at `FAKE_017` (and `Rec1-2`, `FAKE_011`, `FAKE_013`, `FAKE_024`) centroid to define the `±45°` along-/across-flow sectors.
  3. Bed elevation, bed error, and surface/basin masks (BedMachine / Bedmap3).
  4. Exact DC-8 coverage (seasons, flights, trace counts, `2 km` block counts per sector, and `10 km` grid counts).

---

## 3. Verified Literature Additions (Cross-Checked via Web Search `2027-01-01`)

| Paper | Journal / DOI | Verified Note |
| --- | --- | --- |
| **Diez et al. (2018)** | *GRL*, `45(6), 2706–2715`, `10.1002/2017GL076601` | *Basal Settings Control Fast Ice Flow in the Recovery/Slessor/Bailey Region, East Antarctica* (`ICEGRAV-2013`). |
| **Diez et al. (2019)** | *JGR: Earth Surface*, `10.1029/2018JF004799` | *Patchy Lakes and Topographic Origin for Fast Flow in the Recovery Glacier System, East Antarctica*. |
| **Li, Lu & Siegert (2020)** | *Front. Earth Sci.*, `10.3389/feart.2020.00294` | *Radar Sounding Confirms a Hydrologically Active Deep-Water Subglacial Lake in East Antarctica* (`CookE2`: radar area `46 km²` vs altimetry `~145 km²`). |
| **Rippin et al. (2006)** | *J. Glaciol.*, `52(179), 481–490`, `10.3189/172756506781828467` | *Basal conditions beneath enhanced-flow tributaries of Slessor Glacier, East Antarctica* (`STN`, `STC`, `STS`). |
| **Shepherd, Bamber & Ferraccioli (2006)** | *EPSL*, `244(1–2), 323–335`, `10.1016/j.epsl.2006.01.068` | *Subglacial geology in Coats Land, East Antarctica, revealed by airborne magnetics and radar sounding*. |
| **Fan et al. (2022)** *(was listed as "Ma et al. 2022")* | *Remote Sensing*, `14(4), 898`, `10.3390/rs14040898` | Authors: **Yi Fan, Weifeng Hao, Baojun Zhang, Chao Ma, Shengjun Gao, Xiao Shen, and Fei Li**. *Monitoring the Hydrological Activities of Antarctic Subglacial Lakes Using CryoSat-2 and ICESat-2 Altimetry Data*. |

---

## 4. Stage 1 Colab Coverage & Feng 2026 Overlap (`01_stage1_coverage_audit.ipynb`)

- **Feng 2026 (`new_outlines.geojson`) overlap check:**
  - `Rec1-2`: `574.303 km²` (`100.0%`), `0.00 km`
  - `FAKE_017`: `0.000 km²` (`0.0%`), nearest edge **`79.57 km`**
  - `FAKE_024`: `0.000 km²` (`0.0%`), nearest edge **`59.30 km`**
  - `FAKE_011`: `0.000 km²` (`0.0%`), nearest edge **`19.23 km`**
  - `FAKE_013`: `0.000 km²` (`0.0%`), nearest edge **`5.07 km`** *(closest to a published Recovery outline)*
  - *(Wilson 2025 & Livingstone 2022 overlays still pending file paths.)*
- **DC-8 frame counts within `20 km` margin (zero brightness read):**
  - `Rec1-2`: `2011: 16`, `2012: 9`, `2014: 12`, `2016: 9`, `2018: 6` (`70` grid squares, `14` inside)
  - `FAKE_017`: `2011: 24`, `2012: 2`, `2014: 5`, `2016: 0`, `2018: 11` (`77` grid squares, `16` inside)
  - `FAKE_011`: `2011: 13`, `2012: 2`, `2014: 5`, `2016: 3`, `2018: 9` (`88` grid squares, `18` inside)
  - `FAKE_013`: `2011: 24`, `2012: 4`, `2014: 4`, `2016: 4`, `2018: 2` (`77` grid squares, `16` inside)
  - `FAKE_024`: `2011: 16`, `2012: 0`, `2014: 2`, `2016: 0`, `2018: 12` (`70` grid squares, `14` inside)
- **Flight-date summary (`+20 km` margin, fixed `split('_')[1]` parser):**
  | Target | `2011` | `2012` | `2014` | `2016` | `2018` |
  | --- | --- | --- | --- | --- | --- |
  | **`Rec1-2`** | `4` flights (`20111020, 20111021, 20111029, 20111107`; `16` fr) | `1` (`20121018`; `9` fr) | `2` (`20141025, 20141108`; `12` fr) | `1` (`20161024`; `9` fr) | `1` (`20181018`; `6` fr) |
  | **`FAKE_017`** | **`2` flights** (`20111021, 20111030`; `24` fr) | `1` (`20121102`; `2` fr) | `1` (`20141108`; `5` fr) | `0` | **`2` flights** (`20181010, 20181018`; `11` fr) |
  | **`FAKE_011`** | `3` flights (`20111020, 20111029, 20111107`; `13` fr) | `1` (`20121018`; `2` fr) | `2` (`20141025, 20141108`; `5` fr) | `1` (`20161024`; `3` fr) | `1` (`20181011`; `9` fr) |
  | **`FAKE_013`** | `3` flights (`20111021, 20111029, 20111107`; `24` fr) | `1` (`20121018`; `4` fr) | `1` (`20141025`; `4` fr) | `1` (`20161024`; `4` fr) | `1` (`20181018`; `2` fr) |
  | **`FAKE_024`** | `4` flights (`20111021, 20111029, 20111030, 20111107`; `16` fr) | `0` | `1` (`20141108`; `2` fr) | `0` | `2` (`20181010, 20181018`; `12` fr) |
  - **Key takeaway:** Flight consistency IS testable in **both `2011` and `2018`** for `FAKE_017` (and `FAKE_024`), and in `2011` & `2014` for `Rec1-2` (while `Rec1-2` `2012/2016/2018` are single-flight → flight consistency `not testable`). Note `20181018` crosses `Rec1-2`, `FAKE_017`, `FAKE_013`, and `FAKE_024`.

---

## 5. Centroid Ice-Flow Velocities (`02_velocity_azimuth_lookup.ipynb`, `2027-01-02`)

**Source:** MEaSUREs InSAR-Based Antarctica Ice Velocity Map (`NSIDC-0484`, Version 2 download `antarctica_ice_velocity_450m_v2.nc`; `450 m` spacing; internal NetCDF `id: vel_nsidc.CF16.nc`, `product_version: ''`, `1995-01-01` to `2016-12-31`, creator J. Mouginot).  
**Convention:** `grid_az_deg = degrees(arctan2(vx, vy)) % 360` (clockwise from `+y` / grid north in `EPSG:3031`), matching `assign_sector` in `03_stage2_defrost_tests.ipynb`. `true_az_deg = (grid_az_deg - lon) % 360`.  
**Reliability criterion (proposed, pending Amendment A2):** finite `vx, vy, ex, ey`, `speed > 0`, and `σ_θ ≤ 22.5°` (independent-error approximation).

| Target | `vx` (`m/yr`) | `vy` (`m/yr`) | `ex` (`m/yr`) | `ey` (`m/yr`) | Speed (`m/yr`) | Grid Az (`°`) | True Az (`°`) | `σ_θ` (`°`) | Status | Reason |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| **`Rec1-2`** | `−194.36` | `−169.14` | `1.25` | `1.56` | `257.65` | **`229.0`** | `257.2` | `±0.3` | **`reliable`** | `σ_θ ≤ 22.5°` |
| **`FAKE_017`** | `−282.17` | `−335.53` | `1.37` | `1.53` | `438.41` | **`220.1`** | `249.3` | `±0.2` | **`reliable`** | `σ_θ ≤ 22.5°` |
| **`FAKE_011`** | `−478.77` | `−91.12` | `0.77` | `1.11` | `487.36` | **`259.2`** | `293.7` | `±0.1` | **`reliable`** | `σ_θ ≤ 22.5°` |
| **`FAKE_013`** | `−93.06` | `67.02` | `1.03` | `1.38` | `114.68` | **`305.8`** | `337.8` | `±0.6` | **`reliable`** | `σ_θ ≤ 22.5°` |
| **`FAKE_024`** | `−5.78` | `8.66` | `2.52` | `2.56` | `10.41` | **`326.3`** | `354.4` | `±13.9` | **`reliable`** | `σ_θ ≤ 22.5°` |

- **Result:** All 5 targets pass (`reliable`), so **no compass fallback is triggered** for any target.
- **Note:** `FAKE_017` sits in fast flow (`438.41 m/yr`), whereas `FAKE_024` (`25 km` E) sits in slow flow (`10.41 m/yr`, `±13.9°` — passes the `22.5°` threshold, though with much wider uncertainty than the other four).


