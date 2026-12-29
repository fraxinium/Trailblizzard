# Run in the SAME Colab session, after notebook 04 (uses fr, sf, lake_table, OUT, CRS).
import io, zipfile, requests, tempfile, pathlib
import numpy as np, pandas as pd, geopandas as gpd
from shapely.geometry import Polygon

def get_zip(rec, name):
    meta = requests.get(f'https://zenodo.org/api/records/{rec}', timeout=60).json()
    url = next(f['links']['self'] for f in meta['files'] if f['key'] == name)
    return zipfile.ZipFile(io.BytesIO(requests.get(url, timeout=120).content))

ref = sf.set_index('name').geometry.make_valid()

def csv_outline(df, name):
    """Find which two columns are the coordinates. Returns (polygon, how) for every reading that lands near Recovery."""
    num = df.apply(pd.to_numeric, errors='coerce').dropna(axis=1, how='all').dropna()
    hits = []
    for i in num.columns:
        for j in num.columns:
            if i == j: continue
            a, b = num[i].to_numpy(float), num[j].to_numpy(float)
            if np.all((b >= -90) & (b <= -60)) and np.all(np.abs(a) <= 360):
                g = gpd.GeoSeries([Polygon(zip(a, b))], crs=4326).to_crs(CRS).iloc[0]; how = f'lon={i}, lat={j}'
            elif np.abs(a).max() > 1000 and np.abs(b).max() > 1000:
                g = Polygon(zip(a, b)); how = f'x={i}, y={j} (EPSG:3031 assumed)'
            else: continue
            if g.area > 0 and g.distance(ref['Rec2']) < 600_000:
                hits.append((g.buffer(0), how))
    return hits

new, problems = [], []
z = get_zip('18354195', 'lake outlines.zip')
print(z.read('lake outlines/README.txt').decode(errors='replace'))
for n in z.namelist():
    if not n.endswith('.csv'): continue
    name = pathlib.Path(n).stem
    df = pd.read_csv(io.BytesIO(z.read(n)), sep=None, engine='python')
    if name == 'Rec2': print('Rec2.csv first rows:\n', df.head())
    hits = csv_outline(df, name)
    if not hits: problems.append(name); continue
    # if several readings fit, take the one closest to the older outline of the same lake
    base = name.split('-')[0]
    anchor = ref[base] if base in ref.index else ref['Rec2']
    g, how = min(hits, key=lambda h: h[0].centroid.distance(anchor.centroid))
    new.append(dict(name=name, source='Recovery2026', basin='Recovery', geometry=g))
    if base in ref.index:
        print(f'{name}: {how}; {g.centroid.distance(anchor.centroid)/1000:.0f} km from SF2018 {base}')

tmp = pathlib.Path(tempfile.mkdtemp())
w = get_zip('16330565', 'Wilson_2025_Antarctica_SGL_data_and_code.zip')
for n in w.namelist():
    if n.endswith('_lake_boundaries.zip') and '__MACOSX' not in n:
        zipfile.ZipFile(io.BytesIO(w.read(n))).extractall(tmp / pathlib.Path(n).stem)
region = ref[[i for i in ref.index if i.startswith('Rec')]].union_all().convex_hull.buffer(100_000)
for p in tmp.rglob('*'):
    if p.suffix.lower() not in ('.shp', '.gpkg', '.geojson') or '__MACOSX' in str(p): continue
    g = gpd.read_file(p)
    if g.crs is None: problems.append(p.name + ' (no CRS)'); continue
    g = g.to_crs(CRS); g.geometry = g.geometry.make_valid(); g = g[g.intersects(region)]
    if len(g):
        new.append(dict(name=p.stem, source='Wilson2025', basin='near Recovery', geometry=g.union_all()))

print('Could not read:', problems or 'none')
new = gpd.GeoDataFrame(new, crs=CRS)
print(new.groupby('source').size() if len(new) else 'No outlines read')
if len(new):
    new.to_file(f'{OUT}/new_outlines.geojson', driver='GeoJSON')
    t2 = lake_table(fr, new, buffers=(0,))
    t2.to_csv(f'{OUT}/new_lake_coverage.csv', index=False)
    print(t2.pivot_table(index=['source', 'lake'], columns='season', values='unique_km', aggfunc='sum').fillna(0).round(1).to_string()
          if len(t2) else 'No new outline is crossed by these frames')
