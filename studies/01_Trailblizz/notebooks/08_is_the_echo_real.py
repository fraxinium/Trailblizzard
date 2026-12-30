# Run in the same Colab session, after cell 07. Downloads only the frames near Rec1-2 (a few hundred MB at most).
import numpy as np, pandas as pd, geopandas as gpd
W, GAP, THR = 0.5e-6, 2.0e-6, 6.0   # window half-width (s), noise window offset (s), threshold (dB)
lake = new[new['name'] == 'Rec1-2'].geometry.iloc[0]
zone = lake.buffer(10_000)
near = fr[fr.intersects(zone)]
print(len(near), 'frames to read')
out, failed = [], []
for i in range(len(near)):
    row = near.iloc[[i]]
    try:
        bed = next(v for k, v in opr.get_layers(row.iloc[0].to_dict(), errors='error').items() if k.split(':')[-1] == 'bottom')
        ds = opr.load_frames(row)[0].transpose('twtt', 'slow_time')
        t = ds.slow_time.values.astype('datetime64[ns]').astype('int64')
        lt = bed.slow_time.values.astype('datetime64[ns]').astype('int64')
        pick = np.interp(t, lt, bed.twtt.values, left=np.nan, right=np.nan)
        pts = gpd.points_from_xy(ds.Longitude.values, ds.Latitude.values, crs=4326).to_crs(CRS)
        inside, close = pts.within(lake), pts.within(zone)
        us, data = ds.twtt.values, np.abs(ds.Data.values)
        def peak(j, centre):
            a, b = np.searchsorted(us, [centre - W, centre + W])
            if b >= len(us) or b - a < 3: return np.nan
            return 10 * np.log10(np.nanmax(data[a:b, j]) + 1e-30)
        for j in np.flatnonzero(close & np.isfinite(pick)):
            s, n1, n2 = peak(j, pick[j]), peak(j, pick[j] + GAP), peak(j, pick[j] + 2 * GAP)
            if np.isfinite([s, n1, n2]).all():
                out.append(dict(season=row['collection'].iloc[0], frame=row['id'].iloc[0],
                                where='inside' if inside[j] else 'outside', excess_db=s - n1, false_db=n1 - n2))
    except Exception as e:
        failed.append((row['id'].iloc[0], str(e)[:100]))

res = pd.DataFrame(out)
res.to_csv(f'{OUT}/rec1-2_echo_check.csv', index=False)
s = res.groupby(['season', 'where']).agg(picks=('excess_db', 'size'),
    echo_seen_pct=('excess_db', lambda x: round(100 * (x > THR).mean())),
    false_alarm_pct=('false_db', lambda x: round(100 * (x > THR).mean())))
print(s.to_string())
print(len(failed), 'frames failed', failed[:3])
