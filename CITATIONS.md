# Citations, Datasets & DOIs

Every dataset, paper, and software library used in this pipeline must be recorded here with its version, DOI/URL, and access date.

## Literature

| Reference | DOI | Role |
|---|---|---|
| Humbert et al. (2018), *Missing Evidence of Widespread Subglacial Lakes at Recovery Glacier, Antarctica*, JGR: Earth Surface | `10.1029/2017JF004591` | Prior radar study; deep-trunk missing-bed note |
| Diez et al. (2019), *Patchy Lakes and Topographic Origin for Fast Flow in the Recovery Glacier System, East Antarctica*, JGR: Earth Surface | `10.1029/2018JF004799` | Patchy water hypothesis |
| Feng, Dong, Yangyang, & Hao (2026), *Analysis of long-term dynamic changes of subglacial lakes in the Recovery Ice Stream, Antarctica*, The Cryosphere 20, 2417 | `10.5194/tc-20-2417-2026` | Active lakes RecN1–N14 |
| Fricker et al. (2014) *(confirm full citation & DOI at G0)* | `[verify]` | IceBridge basal accretion context |
| `Dongsh/EisVAE` — *Deep clustering in subglacial radar reflectance reveals subglacial lakes* | `https://github.com/Dongsh/EisVAE` | Closest ML-on-radar prior work (1D bed waveform VAE + clustering) |
| `weiji14/deepicedrain` — ICESat-2 subglacial lake drainage toolkit | `https://github.com/weiji14/deepicedrain` | Related altimetry-side open-source toolkit |
| `englacial/xopr` — Open Polar Radar Python library | `https://github.com/englacial/xopr` | Core OPR STAC/xarray access dependency |

## Datasets (Verify Access & Exact Versions at Gate G0)

| Logical ID | Source / Product | DOI / Identifier | Status | Access Date |
|---|---|---|---|---|
| `opr_recovery` | Open Polar Radar / CReSIS (`2009`, `2011`, `2012_Antarctica_DC8` [9.5 MHz]; `2014`, `2016`, `2018_Antarctica_DC8` [50 MHz]) | via `xopr==0.7.0` STAC catalog (`oprdata`/`oprdata` basic auth) | Verified access | 2026-12-28 |
| `awi_2014_thickness` | AWI 2014 Recovery Glacier ice thickness | `10.1594/PANGAEA.894292` | Verified DOI | — |
| `awi_2014_atten` | AWI 2014 Recovery Glacier attenuation rates | `10.1594/PANGAEA.894289` | `[verify]` | — |
| `bas_icegrav_2013` | BAS ICEGRAV-2013 PASIN | UK Polar Data Centre | `[verify access]` | — |
| `bedmachine_v4` | MEaSUREs BedMachine Antarctica v4 (NSIDC-0756) | `10.5067/POJQI54A45HX` | Verified DOI | — |
| `bedmap3` | Bedmap3 (bed, thickness, data-count, uncertainty) | `10.5285/2d0e4791-8e20-46a3-80e4-f5f6716025d2` | `[verify]` | — |
| `lakes_livingstone_2022` | Livingstone et al. (2022) subglacial lake inventory | `10.15131/shef.data.18094037.v1` | `[verify]` | — |
| `lakes_wilson_2025` | Wilson et al. (2025) CryoSat-2 85 new active lakes | `10.5281/zenodo.16330564` | Verified DOI | 2026-12-29 |
| `lakes_recovery_2026` | 2026 Recovery outlines (`lake outlines.zip`) | `zenodo.org/records/18354195` | Verified access | 2026-12-29 |
| `icesat2_atl11_atl06` | ICESat-2 ATL11 & ATL06 via `earthaccess` / SlideRule | `[verify]` | `[verify]` | — |
| `itslive_velocity` | ITS_LIVE glacier velocity mosaics (`stac.itslive.cloud`) | via STAC | Verified URL | — |
| `rema_dem` | REMA (`stac.pgc.umn.edu/api/v1/`) | via STAC | Verified URL | — |
