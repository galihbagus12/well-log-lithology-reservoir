# ADWL Reservoir Analysis

![Project banner](assets/banner.svg)

ADWL reservoir well-log analysis and Gassmann fluid substitution with synthetic teaching data.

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
| `data well reservoir.xlsx` | PRESENT |
| `data well reservoir.xlsx` | PRESENT |
| `data well.xlsx` | PRESENT |
| `data well gassman.xlsx` | PRESENT |
| `data well reservoir.xlsx` | PRESENT |
| `data well.xlsx` | PRESENT |
| `data res reservoir.xlsx` | PRESENT |
| `zona_interest.png` | PRESENT |

See `DATA_MANIFEST.md` for original paths and next actions.

## Notebooks

| Notebook | Status | Notes |
|---|---|---|
| `adwl_gassmann_fluid_substitution.ipynb` | RUNNABLE |  |
| `adwl_reservoir_interval_plotting.ipynb` | RUNNABLE |  |
| `adwl_reservoir_well_analysis.ipynb` | RUNNABLE |  |
| `adwl_reservoir_well_copy.ipynb` | RUNNABLE |  |
| `adwl_reservoir_well_excel_trial.ipynb` | RUNNABLE |  |

## Generated figures

![SYNTHETIC reservoir well logs for ADWL notebooks.](assets/figures/synthetic_adwl_well.png)

*SYNTHETIC reservoir well logs for ADWL notebooks. Source: `synthetic demo data (tools/make_synthetic_data.py)`.*


## Notes

- Notebook outputs were cleared to keep the repository small; rerun a notebook to regenerate plots.

- **SYNTHETIC demo data:** some datasets here are generated synthetically (fixed seed 2026) 
  for teaching and reproducibility; they are not real field measurements.
