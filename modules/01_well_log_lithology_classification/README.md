# Well Log Lithology Classification

![Project banner](assets/banner.svg)

Lithology classification from LAS well logs using KNN and Random Forest, including missing-value preprocessing.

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
| `well_25_11_19_s.las` | PRESENT |
| `25_11-23.las` | PRESENT |
| `25_11-24.las` | PRESENT |
| `litho_nomenclature_kingdom.xlsx` | PRESENT |
| `tabel act pred.xlsx` | PRESENT |
| `15_9-19.csv` | PRESENT |
| `well_25_11_19_s.las` | PRESENT |
| `litho_nomenclature_kingdom.xlsx` | PRESENT |
| `tabel act pred.xlsx` | PRESENT |
| `well_25_11_19_s.las` | PRESENT |
| `tabel act pred.xlsx` | PRESENT |
| `25_10-8.las` | PRESENT |
| `tabel act pred.xlsx` | PRESENT |
| `welllog_missing_value_plot.las` | PRESENT |
| `welllog_trial_dataset.xlsx` | PRESENT |
| `well_25_11_19_s.las` | PRESENT |
| `25_11-23.las` | PRESENT |
| `25_11-24.las` | PRESENT |
| `litho_nomenclature_kingdom.xlsx` | PRESENT |
| `well_25_11_19_s.las` | PRESENT |
| `25_11-23.las` | PRESENT |
| `25_11-24.las` | PRESENT |
| `litho_nomenclature_kingdom.xlsx` | PRESENT |
| `well_25_11_19_s.las` | PRESENT |
| `25_11-23.las` | PRESENT |
| `25_11-24.las` | PRESENT |
| `mfn-02_w1.las` | PRESENT |
| `25_11-23.las` | PRESENT |
| `25_11-23.las` | PRESENT |

See `DATA_MANIFEST.md` for original paths and next actions.

## Notebooks

| Notebook | Status | Notes |
|---|---|---|
| `lithology_knn_25_10_8.ipynb` | RUNNABLE |  |
| `lithology_knn_fsbt.ipynb` | RUNNABLE |  |
| `lithology_knn_fsbt_preprocessing.ipynb` | RUNNABLE |  |
| `lithology_random_forest.ipynb` | RUNNABLE |  |
| `welllog_csv_lithology_faiz.ipynb` | RUNNABLE |  |
| `welllog_excel_preprocessing.ipynb` | RUNNABLE |  |
| `welllog_lasio_25_11_23_cleaning.ipynb` | RUNNABLE |  |
| `welllog_lasio_25_11_23_missing_values.ipynb` | RUNNABLE |  |
| `welllog_lasio_mfn02_w1.ipynb` | RUNNABLE |  |
| `welllog_lasio_three_wells.ipynb` | RUNNABLE |  |
| `welllog_missing_value_plotting.ipynb` | RUNNABLE |  |
| `welllog_preprocessing_knn_lithology.ipynb` | RUNNABLE |  |
| `welllog_three_wells_preprocessing.ipynb` | RUNNABLE |  |

## Generated figures

![Gamma ray, density, and neutron curves from the LAS file.](assets/figures/well_25_11_19_las_curves.png)

*Gamma ray, density, and neutron curves from the LAS file. Source: `well_25_11_19_s.las`.*

![SYNTHETIC well-log curves for missing-data notebooks.](assets/figures/synthetic_well_log_01.png)

*SYNTHETIC well-log curves for missing-data notebooks. Source: `synthetic demo data (tools/make_synthetic_data.py)`.*


## Notes

- Notebook outputs were cleared to keep the repository small; rerun a notebook to regenerate plots.

- **SYNTHETIC demo data:** some datasets here are generated synthetically (fixed seed 2026) 
  for teaching and reproducibility; they are not real field measurements.
