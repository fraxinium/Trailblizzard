# Defrost (`02_Defrost`) — Rule 2 Supplement: Feng 2026 `RecN11–14` Check

**Date:** `2027-01-02`  
**Source:** Zenodo record `18354195` (`10.5281/zenodo.18354195`, file `lake outlines.zip`, 25 CSVs).  
**Context:** When `04_stage2_defrost_tests_a3.ipynb` loaded Rule 2 polygons, it printed `Loaded 167 Rule 2 polygons` (`156` Wilson 2025 + `11` Feng 2026: `Rec1-2`, `RecN1`–`RecN10`). `RecN11`–`RecN14` were missing because Study #1's `05_read_new_outlines_cell.py` filtered out any polygon with `g.distance(ref['Rec2']) >= 600_000` m (`600 km`).

## Script Executed in Colab

```python
import io, zipfile, requests, pathlib
import numpy as np, pandas as pd, geopandas as gpd
from shapely.geometry import Polygon
from shapely.affinity import translate

meta = requests.get('https://zenodo.org/api/records/18354195', timeout=60).json()
print('Zenodo version:', meta.get('metadata', {}).get('version'), '| DOI:', meta.get('doi'))
url = next(f['links']['self'] for f in meta['files'] if f['key'] == 'lake outlines.zip')
z = zipfile.ZipFile(io.BytesIO(requests.get(url, timeout=120).content))

csvs = sorted(n for n in z.namelist() if n.endswith('.csv'))
print(f'Total CSVs in zip: {len(csvs)}')
print(csvs)

r12_df = pd.read_csv(io.BytesIO(z.read('lake outlines/Rec1-2.csv')), sep=None, engine='python', header=None)
r12_num = r12_df.apply(pd.to_numeric, errors='coerce').dropna(how='any')
r12_poly = Polygon(zip(r12_num.iloc[:, 0], r12_num.iloc[:, 1])).buffer(0)
shifts = {'Rec1-2': (0, 0), 'FAKE_017': (-75e3, 100e3), 'FAKE_011': (-75e3, -75e3), 'FAKE_013': (-75e3, 0), 'FAKE_024': (-50e3, 100e3)}
t_polys = {k: translate(r12_poly, dx, dy) for k, (dx, dy) in shifts.items()}

for stem in ('RecN11', 'RecN12', 'RecN13', 'RecN14'):
    df = pd.read_csv(io.BytesIO(z.read(f'lake outlines/{stem}.csv')), sep=None, engine='python', header=None)
    num = df.apply(pd.to_numeric, errors='coerce').dropna(how='any')
    poly = Polygon(zip(num.iloc[:, 0], num.iloc[:, 1])).buffer(0)
    dists = {k: round(poly.distance(g) / 1000.0, 1) for k, g in t_polys.items()}
    print(f'{stem}: area={poly.area/1e6:.1f} km2 | edge dist (km): {dists}')
```

## Output

```text
Zenodo version: None | DOI: 10.5281/zenodo.18354195
Total CSVs in zip: 25
['lake outlines/Rec1-1.csv', 'lake outlines/Rec1-2.csv', 'lake outlines/Rec2.csv', 'lake outlines/Rec3.csv', 'lake outlines/Rec4.csv', 'lake outlines/Rec5.csv', 'lake outlines/Rec6-1.csv', 'lake outlines/Rec6-2.csv', 'lake outlines/Rec7.csv', 'lake outlines/Rec8.csv', 'lake outlines/Rec9.csv', 'lake outlines/RecN1.csv', 'lake outlines/RecN10.csv', 'lake outlines/RecN11.csv', 'lake outlines/RecN12.csv', 'lake outlines/RecN13.csv', 'lake outlines/RecN14.csv', 'lake outlines/RecN2.csv', 'lake outlines/RecN3.csv', 'lake outlines/RecN4.csv', 'lake outlines/RecN5.csv', 'lake outlines/RecN6.csv', 'lake outlines/RecN7.csv', 'lake outlines/RecN8.csv', 'lake outlines/RecN9.csv']

RecN11: area=68.0 km2 | edge dist (km): {'Rec1-2': 761.0, 'FAKE_017': 858.0, 'FAKE_011': 824.8, 'FAKE_013': 834.7, 'FAKE_024': 834.1}
RecN12: area=249.1 km2 | edge dist (km): {'Rec1-2': 934.4, 'FAKE_017': 1021.5, 'FAKE_011': 1006.3, 'FAKE_013': 1009.2, 'FAKE_024': 996.9}
RecN13: area=73.7 km2 | edge dist (km): {'Rec1-2': 970.6, 'FAKE_017': 1064.2, 'FAKE_011': 1036.2, 'FAKE_013': 1044.7, 'FAKE_024': 1039.9}
RecN14: area=147.6 km2 | edge dist (km): {'Rec1-2': 687.8, 'FAKE_017': 801.2, 'FAKE_011': 728.6, 'FAKE_013': 755.7, 'FAKE_024': 779.7}
```

## Summary

- **No trigger from the Wilson 2025 (`156` outlines) and Feng 2026 (`RecN1–14`) outlines; Livingstone 2022 is `not testable` (points only).**
- All four omitted outlines (`RecN11–14`) are **687.8–1,064.2 km** away from every target polygon edge, so none can overlap any target trace.
- Excluding `Rec1-2`'s own Feng 2026 outline from Rule 2 was a **judgement call** (Rule 2 names `RecN1–14`, and self-enrichment fails since `100%` is not strictly greater than `100%`).
