"""Write reports/analysis_report.md from the generated data."""

from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]


def load():
    data = ROOT / "data"
    return (
        pd.read_csv(data / "customers.csv"),
        pd.read_csv(data / "orders.csv", parse_dates=["order_date"]),
        pd.read_csv(data / "products.csv"),
    )


def metrics():
    customers, orders, products = load()
    done = orders[orders["order_status"].isin(["Completed", "Shipped"])]
    spend = done.groupby("customer_id")["total_amount"].sum().sort_values(ascending=False)
    by_category = (
        done.merge(products, on="product_id").groupby("category")["total_amount"].sum()
        .sort_values(ascending=False)
    )
    by_country = (
        done.merge(customers, on="customer_id").groupby("country")["total_amount"].sum()
        .sort_values(ascending=False)
    )
    return {
        "orders": len(orders),
        "customers": len(customers),
        "buyers": len(spend),
        "products": len(products),
        "start": orders["order_date"].min().strftime("%d %b %Y"),
        "end": orders["order_date"].max().strftime("%d %b %Y"),
        "revenue": done["total_amount"].sum(),
        "aov": done["total_amount"].mean(),
        "fulfilled": len(done) / len(orders),
        "top20": spend.head(round(len(spend) * 0.2)).sum() / spend.sum(),
        "repeat": (done.groupby("customer_id").size() > 1).mean(),
        "status": orders["order_status"].value_counts(normalize=True),
        "category": by_category,
        "country": by_country,
    }


def table(series, label, value, fmt):
    rows = "\n".join(f"| {name} | {fmt(v)} |" for name, v in series.items())
    return f"| {label} | {value} |\n|---|---|\n{rows}"


def main():
    m = metrics()
    money = lambda v: f"${v:,.0f}"
    report = f"""# E-Commerce Sales Analytics: Report

The data is synthetic, created by `data/data_generation.py` (fixed seed) for practice.
The findings describe this sample and not a real business.

{m['orders']:,} orders, {m['customers']} customers, {m['products']} products, {m['start']} to {m['end']}.
Revenue counts Completed and Shipped orders only.

## Key metrics

| Metric | Value |
|---|---|
| Revenue | {money(m['revenue'])} |
| Average order value | {money(m['aov'])} |
| Orders completed or shipped | {m['fulfilled']:.1%} |
| Revenue from the top 20% of buyers | {m['top20']:.1%} |
| Buyers with more than one order | {m['repeat']:.1%} |

## Revenue by category

{table(m['category'], 'Category', 'Revenue', money)}

## Revenue by country

{table(m['country'], 'Country', 'Revenue', money)}

## Order status

{table(m['status'], 'Status', 'Share of orders', lambda v: f'{v:.1%}')}
"""
    (ROOT / "reports" / "analysis_report.md").write_text(report, encoding="utf-8")
    print("Report written to reports/analysis_report.md")


if __name__ == "__main__":
    main()
