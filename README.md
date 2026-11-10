# olist-analysis

Decision-oriented analysis of the [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) using SQL (DuckDB) and Python.

> Work in progress. Analysis questions, findings, and recommendations will be added as the project develops.

## Repository structure

```
olist-analysis/
├── data/raw/          # Kaggle CSV files (not tracked; see Setup)
├── notebooks/         # Exploratory and analysis notebooks
├── sql/               # Finalized SQL queries
├── scripts/
│   └── load_data.py   # Loads the CSV files into a DuckDB database
├── requirements.txt
└── README.md
```

## Setup

1. Clone this repository and create a virtual environment:
   ```bash
   git clone https://github.com/hiroki-kaifu/olist-analysis.git
   cd olist-analysis
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```
2. Download the dataset from Kaggle and extract the CSV files into `data/raw/`:
   ```bash
   mkdir -p data/raw
   ```
3. Build the local database:
   ```bash
   python scripts/load_data.py
   ```
   This creates `olist.duckdb` in the repository root.

## Data

The dataset is published by Olist on Kaggle under the CC BY-NC-SA 4.0 license. It is not redistributed in this repository.
