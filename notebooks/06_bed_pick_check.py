# Run in the same Colab session, after notebook 04 and cell 05 (uses opr, fr, new, OUT, CRS).
# Downloads only the small layer (pick) files, not the radar images.
import numpy as np, pandas as pd, geopandas as gpd, warnings
rows, failed = [], []
for name in ['Rec1-2', 'Rec2', 'RecN2']:
    lake = new[new['name'] == name].geometry.iloc[0]
    zone = lake.buffer(10_000)
    for _, f in fr[fr.intersects(zone)].iterrows():
        try:
            layers = opr.get_layers(f.to_dict(), errors='error')
            bed = next(v for k, v in layers.items() if k.split(':')[-1] == 'bottom')
            pts = gpd.points_from_xy(bed['lon'].values, bed['lat'].values, crs=4326).to_crs(CRS)
            twtt = bed['twtt'].values
            qual = bed['quality'].values if 'quality' in bed else np.full(len(twtt), np.nan)
            inside, near = pts.within(lake), pts.within(zone)
            for where, m in [('inside', inside), ('0-10 km outside', near & ~inside)]:
                rows.append(dict(lake=name, season=f['collection'], where=where, traces=int(m.sum()),
                                 picked=int(np.isfinite(twtt[m]).sum()),
                                 good=int((np.isfinite(twtt[m]) & (qual[m] == 1)).sum())))
        except Exception as e:
            failed.append((name, f['id'], str(e)[:100]))

res = pd.DataFrame(rows)
if len(res):
    s = res.groupby(['lake', 'season', 'where'])[['traces', 'picked', 'good']].sum()
    s = s[s.traces > 0]
    s['picked_%'] = (100 * s.picked / s.traces).round(0)
    s['good_%'] = (100 * s.good / s.traces).round(0)
    s.to_csv(f'{OUT}/bed_pick_coverage.csv')
    print(s.to_string())
print(len(failed), 'frames failed')
for x in failed[:5]: print(x)
