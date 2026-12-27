# E-Commerce Sales Analytics

Sales, customer and product analysis in Python and SQL on a **synthetic** e-commerce dataset generated for practice.

![Sales overview](images/dashboard_overview.png)

## Results

1,000 orders, 500 customers, 50 products, January 2023 to July 2024. Revenue counts completed and shipped orders.

| Metric | Value |
|---|---|
| Revenue | $1,775,989 |
| Average order value | $2,355 |
| Orders completed or shipped | 75.4% |
| Revenue from the top 20% of buyers | 45.5% |
| Top category | Clothing ($337,742) |

Full tables are in the [analysis report](reports/analysis_report.md). Because the data is random, these figures show the method and are not business findings.

## What it covers

- Synthetic data generation with a fixed seed
- Customer segmentation using recency, frequency and spend (RFM)
- Sales trend, product, category and country analysis
- Interactive Plotly dashboard and static Matplotlib charts
- [SQL queries](sql_queries/)

## Run it

```bash
git clone https://github.com/Akash82945/E-Commerce-Sales-Analytics.git
cd E-Commerce-Sales-Analytics
pip install -r requirements.txt
python data/data_generation.py
python src/build_report.py
python src/create_dashboard.py
```

Then open `output/dashboard_master.html` in a browser.

## Project structure

```text
data/          data_generation.py and the CSV files it creates
src/           loading, analysis, report and dashboard scripts
sql_queries/   analysis queries
reports/       analysis_report.md
images/        overview chart
```
