# Olist E-Commerce: What Drives Negative Reviews?

An analysis of ~96,000 orders from Olist, a Brazilian e-commerce marketplace, asking:

> **Do negative reviews come from slow delivery, or from missing the estimated delivery date — and what should the business do about it?**

## Key findings

- **Missing the estimated date matters more than delivery time.** At the same delivery time, late orders receive far more 1–2 star reviews (e.g., 37% vs. 9% for orders delivered in 8–16 days).
- **Estimates are already conservative.** The median order arrives 12 days early, so extending all estimates by 3 days would reduce the low-score rate by only about 0.4–1.1 percentage points (from 12.8%).
- **Late deliveries are concentrated by region.** São Paulo and Rio de Janeiro account for 51% of late orders; Northeast states have the highest late rates (14–21%).

**Recommendation:** Reduce late deliveries starting with Rio de Janeiro, and test later estimates only in the Northeast states rather than across the board.

📄 **[Read the one-page memo](reports/memo_delivery_and_reviews.md)**

![Low-score rate by delivery time](figures/fig1_low_score_rate_by_delivery_days.png)

## Approach

| Step | Notebook |
|---|---|
| Check table structure, keys, missing values, and data caveats | [`01_data_checks.ipynb`](notebooks/01_data_checks.ipynb) |
| Separate the effects of delivery time and lateness; estimate impact; compare regions | [`02_delivery_delay_vs_reviews.ipynb`](notebooks/02_delivery_delay_vs_reviews.ipynb) |

Methods are deliberately simple: SQL aggregation, comparisons at matched delivery times to control for confounding, a sensitivity check on group boundaries, and rough impact estimates with stated assumptions.

## Data caveats

- One order can have several reviews, and one review can cover several orders; the most recent review per order is used.
- A few `delivered` orders have no delivery date (8), and a few `canceled` orders have one (6); analysis uses delivered orders with a delivery date.
- Results are associations from observational data, not causal effects.

## Tools

DuckDB (SQL) · Python (pandas, matplotlib) · Jupyter

AI assistance (Claude) was used for code review, debugging, and editing; the analysis questions, decisions, and conclusions are my own.

## Reproduce

1. Download the [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) from Kaggle and place the CSV files in `data/raw/`.
2. Install dependencies and load the data:
   ```bash
   pip install -r requirements.txt
   python scripts/load_data.py
   ```
3. Run the notebooks in `notebooks/` in order.

The data is not included in this repository (license: CC BY-NC-SA 4.0).

## Repository structure

```
data/raw/        # Kaggle CSVs (not tracked)
scripts/         # load_data.py: loads CSVs into olist.duckdb
notebooks/       # 01 data checks, 02 analysis
figures/         # exported charts
reports/         # one-page memo
```
