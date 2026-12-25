# Reservoir Lithology Classification

![Project banner](assets/banner.svg)

Reservoir lithology and porosity classification from synthetic LAS/Excel logs.

**Project status:** RUNNABLE

## How to run

```bash
# from this repository root
jupyter notebook
```

## Special dependencies

Use `requirements.txt` in the repository root.

## Data

| File | Status |
|---|---|
| `15_9-17.las` | PRESENT |
| `cleaned_15_9-17.las.las` | PRESENT |
| `cleaned_15_9-17.las.xlsx` | PRESENT |
| `lithology_histogram.png` | PRESENT |
| `data.csv` | PRESENT |
| `cleaned_githubdata.csv` | PRESENT |
| `cleaned_githubdata.las` | PRESENT |
| `githubdata.las` | PRESENT |
| `cleaned_githubdata.las` | PRESENT |
| `cleaned_githubdata.xlsx` | PRESENT |
| `cleaned_githubdata_unified_carbonate.xlsx` | PRESENT |
| `cleaned_githubdata_with_cutoff.xlsx` | PRESENT |
| `githubdata.las` | PRESENT |
| `lithology_histogram.png` | PRESENT |
| `unified_carbonate_plot.png` | PRESENT |
| `cleaned_githubdata.csv` | PRESENT |
| `cleaned_githubdata.las` | PRESENT |
| `githubdata.las` | PRESENT |
| `1053974013.las.txt` | PRESENT |
| `hasil_perhitungan_las.csv` | PRESENT |
| `interpolated_selected_logs_clipped.csv` | PRESENT |
| `1055545272.las.2.txt` | PRESENT |
| `hasil_perhitungan_las.csv` | PRESENT |
| `interpolated_selected_logs_clipped_2.csv` | PRESENT |
| `1053974037.las.3.txt` | PRESENT |
| `hasil_perhitungan_las.csv` | PRESENT |
| `interpolated_selected_logs_clipped.csv` | PRESENT |
| `mbu-01_logs.las` | PRESENT |
| `mbu-01.txt` | PRESENT |
| `mbu-01_out.las` | PRESENT |

See `DATA_MANIFEST.md` for original paths and next actions.

## Notebooks

| Notebook | Status | Notes |
|---|---|---|
| `lithology_15_9_17_analysis.ipynb` | RUNNABLE |  |
| `lithology_classification_githubdata.ipynb` | RUNNABLE |  |
| `lithology_githubdata_analysis.ipynb` | RUNNABLE |  |
| `lithology_porosity_unified_carbonate.ipynb` | RUNNABLE |  |
| `well1_log_calculation.ipynb` | RUNNABLE |  |
| `well2_log_calculation.ipynb` | RUNNABLE |  |
| `well3_log_calculation.ipynb` | RUNNABLE |  |
| `well_log_mapping_overview.ipynb` | RUNNABLE |  |
| `well_prediction_mbu01.ipynb` | RUNNABLE |  |

## Generated figures

![SYNTHETIC lithology/petrophysics logs for Geores notebooks.](assets/figures/synthetic_geores_logs.png)

*SYNTHETIC lithology/petrophysics logs for Geores notebooks. Source: `synthetic demo data (tools/make_synthetic_data.py)`.*


## Notes

- Notebook outputs were cleared to keep the repository small; rerun a notebook to regenerate plots.

- **SYNTHETIC demo data:** some datasets here are generated synthetically (fixed seed 2026) 
  for teaching and reproducibility; they are not real field measurements.
