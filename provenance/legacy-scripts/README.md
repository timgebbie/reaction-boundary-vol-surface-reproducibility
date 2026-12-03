# Earlier ReportLab renderers

The two development scripts render the earlier v1/v2 figure families. From the repository root, with the packages in `requirements.txt` installed, run either command.

```bash
python provenance/legacy-scripts/02_generate_surfaces.py
python provenance/legacy-scripts/04_generate_refined_figures_v2.py
```

Both read the released structural profiles and use the DejaVu fonts distributed with Matplotlib. Their figures, numeric arrays and historical manifests are written under `local-output/legacy-figures/`. Output filenames in those manifests are relative to that directory. Source, configuration and historical table references refer to the repository root. These optional renderers produce development figures. The [full replay](../../scripts/run_all_v2.py) uses the published Matplotlib figure family.
