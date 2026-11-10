"""Load the Olist CSV files into a local DuckDB database.

Usage (from the repository root):
    python scripts/load_data.py

Expects the Kaggle CSV files in data/raw/ and writes olist.duckdb
to the repository root. Each CSV becomes one table, e.g.
olist_orders_dataset.csv -> orders.
"""

from pathlib import Path

import duckdb

REPO_ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = REPO_ROOT / "data" / "raw"
DB_PATH = REPO_ROOT / "olist.duckdb"


def table_name(csv_path: Path) -> str:
    return csv_path.stem.replace("olist_", "").replace("_dataset", "")


def main() -> None:
    csv_files = sorted(RAW_DIR.glob("*.csv"))
    if not csv_files:
        raise SystemExit(
            f"No CSV files found in {RAW_DIR}. "
            "Download the dataset from Kaggle and extract it there."
        )

    con = duckdb.connect(str(DB_PATH))
    for f in csv_files:
        table = table_name(f)
        con.execute(
            f"CREATE OR REPLACE TABLE {table} AS "
            f"SELECT * FROM read_csv_auto('{f.as_posix()}')"
        )
        n = con.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
        print(f"{table:40s} {n:>10,d} rows")
    con.close()
    print(f"\nLoaded {len(csv_files)} tables into {DB_PATH.name}")


if __name__ == "__main__":
    main()
