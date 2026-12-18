# Wheat Price Analysis

An exploratory data-analysis project based on monthly wheat-price reports.

## Contents

- `YearMonthWiseReport.csv` — source dataset
- `YearMonthWiseReport_Cleaned.csv` — cleaned dataset used by analysis scripts
- `data_cleaning.py` — cleaning steps
- `investigate_data.py` — initial data inspection
- `eda.py` — visual and statistical exploration
- `utils.py` — shared helper code

## Current scope

The repository currently documents data preparation and exploratory analysis. It should not be presented as a completed forecasting model until a reproducible training pipeline, evaluation approach, and reported results are added.

## Run

Install the dependencies used by the scripts, including `pandas`, `matplotlib`, and `seaborn`, then run the desired file from this directory:

```bash
python eda.py
```

