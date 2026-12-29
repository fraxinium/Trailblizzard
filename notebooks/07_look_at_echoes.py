# Run in the same Colab session, after cell 06. Downloads 6 radar frames (a small sample).
import numpy as np, pandas as pd, geopandas as gpd, matplotlib.pyplot as plt
for name in ['Rec1-2', 'Rec2', 'RecN2']:
    lake = new[new['name'] == name].geometry.iloc[0]
    for year in ['2014', '2018']:   # both wideband seasons
        cand = fr[fr['collection'].str.startswith(year) & fr.intersects(lake)]
        if cand.empty: print(name, year, 'no frame'); continue
        best = cand.geometry.intersection(lake).length.idxmax()
        row = cand.loc[[best]]
        try:
            ds = opr.load_frames(row)[0].transpose('twtt', 'slow_time')
            t = ds.slow_time.values.astype('datetime64[ns]').astype('int64')
            pts = gpd.points_from_xy(ds.Longitude.values, ds.Latitude.values, crs=4326).to_crs(CRS)
            km = np.r_[0, np.cumsum(np.hypot(np.diff(pts.x), np.diff(pts.y)))] / 1000
            us = ds.twtt.values * 1e6
            db = 10 * np.log10(np.abs(ds.Data.values) + 1e-30)
            fig, axes = plt.subplots(2, 1, figsize=(12, 9), sharex=True)
            for ax in axes:
                ax.pcolormesh(km, us, db, cmap='gray', shading='auto', rasterized=True,
                              vmin=np.nanpercentile(db, 5), vmax=np.nanpercentile(db, 99))
                ax.set_ylim(45, 0); ax.set_ylabel('two-way time (µs)')
                for x in km[np.flatnonzero(np.diff(pts.within(lake).astype(int)))]:
                    ax.axvline(x, color='cyan', lw=1.5)
            layers = opr.get_layers(row.iloc[0].to_dict())
            for k, v in (layers or {}).items():
                name_k = k.split(':')[-1]
                if name_k in ('surface', 'bottom'):
                    lt = v.slow_time.values.astype('datetime64[ns]').astype('int64')
                    y = np.interp(t, lt, v.twtt.values * 1e6, left=np.nan, right=np.nan)
                    axes[1].plot(km, y, lw=0.8, color='yellow' if name_k == 'surface' else 'red')
            axes[0].set_title(f'{name}, {row.id.iloc[0]}: raw (cyan lines = lake edge)')
            axes[1].set_title('same, with surface (yellow) and bed (red) picks')
            axes[1].set_xlabel('distance along flight (km)')
            fig.savefig(f'{OUT}/echo_{name}_{year}.png', dpi=130, bbox_inches='tight'); plt.show()
        except Exception as e:
            print(name, year, 'FAILED:', str(e)[:200])
