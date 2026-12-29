# Colab Environment Lock Notes

- Do **not** reinstall Colab's preinstalled `torch` unless strictly required.
- At the start of every Colab session, record:
  - Python version
  - `torch.__version__`, `torch.version.cuda`, GPU name (`torch.cuda.get_device_name(0)`)
  - `pip freeze` saved to `/content/drive/MyDrive/trailblizzard/env/colab.lock`
- If Colab updates its `torch` or CUDA version mid-project, re-run the reference resume test (`notebooks/00_session_setup_and_resume_test.ipynb`) and log the change in `PREREGISTRATION.md`.
- Recommended Phase 0 installs on Colab CPU:
  `xopr==0.7.0 geopandas shapely pyproj pystac-client pyarrow rioxarray xarray h5netcdf h5py scipy scikit-learn matplotlib`
  Optional for ICESat-2: `sliderule earthaccess`
