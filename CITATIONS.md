# Citations, Datasets & DOIs

Every dataset, paper, and software library used in this pipeline must be recorded here with its version, DOI/URL, and access date.

## Literature

| Reference | DOI | Role |
|---|---|---|
| Humbert et al. (2018), *Missing Evidence of Widespread Subglacial Lakes at Recovery Glacier, Antarctica*, *JGR: Earth Surface* 123, 2802–2826 | `10.1029/2017JF004591` | Prior Recovery RES study (`LA`–`LD`, `R8`; maps `R1`/`R7`/`R10` as altimetry sites only — no `R1` radargram, basal reflection coefficient, PPC/relative power score, or dB value reported) |
| Diez et al. (2019), *Patchy Lakes and Topographic Origin for Fast Flow in the Recovery Glacier System, East Antarctica*, *JGR: Earth Surface* 124(2), 287–304 | `10.1029/2018JF004799` | Patchy water hypothesis (upstream Recovery Lakes A–D, 150 MHz PASIN) |
| Feng, Dong, Chen, & Hao (2026), *Analysis of long-term dynamic changes of subglacial lakes in the Recovery Ice Stream, Antarctica*, *The Cryosphere* 20(4), 2417–2437 | `10.5194/tc-20-2417-2026` | Splits `Rec1` into `Rec1-1` / `Rec1-2` (uses IceBridge ATM `ILATM2`, ICESat, ICESat-2 — not radar reflectivity) |
| Fricker, Carter, Bell, & Scambos (2014), *Active lakes of Recovery Ice Stream, East Antarctica: a bedrock-controlled subglacial hydrological system*, *Journal of Glaciology* 60(223), 1015–1030 | `10.3189/2014JoG14J063` | 3 IceBridge radar profiles crossing lower Recovery lakes (`2011–2012`), reporting 2–3 km brighter, flatter segments (Fig. 5a: track 305 `Rec3`; Fig. 5b: track 285 `Rec2`; Fig. 5c: track 1297 `Rec1`) |
| Lindzey et al. (2020), *Aerogeophysical characterization of an active subglacial lake system in the David Glacier catchment, Antarctica*, *The Cryosphere* 14, 2217–2233 | `10.5194/tc-14-2217-2020` | Outline misfit & hydraulic-potential context motivating `±2 km` outline buffer check |
| Hills, Siegfried, & Schroeder (2024), *Entrained Water in Basal Ice Suppresses Radar Bed-Echo Power at Active Subglacial Lakes*, *GRL* 51(13), e2024GL109248 | `10.1029/2024GL109248` | `−10.4 dB` mean relative reflectivity over Whillans active lakes (MCoRDS4, `150–450 MHz`, `f_c = 300 MHz`, Basler BT-67) |
| Siegfried & Fricker (2018), *Thirteen years of subglacial lake activity in Antarctica from multi-mission satellite altimetry*, *Annals of Glaciology* 59(76pt1), 42–55 | `10.1017/aog.2017.36` | `SF2018` active-lake inventory (notes no new CryoSat-2 height-change anomalies over `Rec1`) |
| Wilson, S. F., Hogg, A. E., Rigby, R., et al. (2025), *Detection of 85 new active subglacial lakes in Antarctica from a decade of CryoSat-2 data*, *Nature Communications* 16, 8311 | `10.1038/s41467-025-63773-9` | CryoSat-2 inventory of 85 new active Antarctic lakes (altimetry only) |
| Sauthoff, W., Siegfried, M. R., Venturelli, R. A., & Smith, B. E. (2026), *Dynamic Boundaries of Antarctic Active Subglacial Lakes Reveal Underestimated Water Volume Change and Overestimated Lakebed Active Area*, *GRL* 53(2), e2025GL117121 | `10.1029/2025GL117121` | Time-evolving altimetry lake outlines across Antarctica |
| `Dongsh/EisVAE` — *Deep clustering in subglacial radar reflectance reveals subglacial lakes* | `https://github.com/Dongsh/EisVAE` | Closest ML-on-radar prior work (1D bed waveform VAE + clustering) |
| `weiji14/deepicedrain` — ICESat-2 subglacial lake drainage toolkit | `https://github.com/weiji14/deepicedrain` | Related altimetry-side open-source toolkit |
| `englacial/xopr` — Open Polar Radar Python library | `https://github.com/englacial/xopr` | Core OPR STAC/xarray access dependency |

## Datasets (Verify Access & Exact Versions at Gate G0)

| Logical ID | Source / Product | DOI / Identifier | Status | Access Date |
|---|---|---|---|---|
| `opr_recovery` | Open Polar Radar / CReSIS (`2009`, `2011`, `2012_Antarctica_DC8` [9.5 MHz]; `2014`, `2016`, `2018_Antarctica_DC8` [50 MHz]) | via `xopr==0.7.0` STAC catalog (`oprdata`/`oprdata` basic auth) | Verified access | 2026-12-28 |
| `awi_2014_thickness` | AWI 2014 Recovery Glacier ice thickness | `10.1594/PANGAEA.894292` | Verified DOI *(not used in `01_Trailblizz`)* | — |
| `awi_2014_atten` | AWI 2014 Recovery Glacier depth-averaged attenuation rates (Humbert et al., 2018) | `10.1594/PANGAEA.894289` | Verified DOI *(not used in `01_Trailblizz`)* | 2026-12-31 |
| `bas_icegrav_2013` | BAS ICEGRAV-2013 PASIN processed RES (Ferraccioli et al., 2021, UK Polar Data Centre) | `10.5285/c6324118-94a2-4e03-8715-b24b82322a57` | Verified DOI *(not used in `01_Trailblizz`)* | 2026-12-31 |
| `bedmachine_v4` | MEaSUREs BedMachine Antarctica v4 (NSIDC-0756) | `10.5067/POJQI54A45HX` | Verified DOI *(not used in `01_Trailblizz`)* | — |
| `bedmap3` | Bedmap3 gridded ice thickness, bed & surface elevation (Pritchard et al., UK PDC) | `10.5285/2d0e4791-8e20-46a3-80e4-f5f6716025d2` | Verified DOI *(not used in `01_Trailblizz`)* | 2026-12-31 |
| `lakes_livingstone_2022` | Livingstone et al. (2022) global subglacial lake inventory (University of Sheffield Figshare) | `10.15131/shef.data.18094037.v1` | Verified access *(used in `02_Defrost`; points only)* | 2027-01-02 |
| `lakes_wilson_2025` | Wilson et al. (2025) CryoSat-2 85 new active lakes | `10.5281/zenodo.16330564` | Verified access *(used in `02_Defrost`; `156` outlines)* | 2027-01-02 |
| `measures_velocity_450m_v2` | MEaSUREs Antarctica Ice Velocity Map, 450 m spacing (`antarctica_ice_velocity_450m_v2.nc`, 1995–2016) | `NSIDC-0484` v2 | Verified access *(used in `02_Defrost`)* | 2027-01-02 |
| `lakes_recovery_2026` | Feng et al. (2025/2026) Recovery outlines & height series (v3, Open; supersedes v1 Restricted `15494993`) | `10.5281/zenodo.18354195` | Verified DOI *(headerless `[decimal_year, dz]` CSV; no embedded `README.txt` inside zip, units assumed `m`)* | 2026-12-29 |
| `icesat2_atl11_atl06` | NASA NSIDC ICESat-2 ATL11 & ATL06 (v006 / v007) | `10.5067/ATLAS/ATL11.007`, `10.5067/ATLAS/ATL06.007` | Verified DOI *(not used in `01_Trailblizz`)* | 2026-12-31 |
