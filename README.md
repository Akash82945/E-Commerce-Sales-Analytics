<a name="top"></a>
<div align="center">

<img src="assets/banner.svg" width="100%" alt="E-Commerce Sales Analytics"/>

### An End-to-End Sales Analytics Case Study

*From raw orders to customer segments and dashboards.*

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-2563EB?style=for-the-badge)
![Plotly](https://img.shields.io/badge/Plotly-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)

[![View Dashboard](https://img.shields.io/badge/VIEW_DASHBOARD-0078D4?style=for-the-badge)](#dashboard)
[![Explore SQL](https://img.shields.io/badge/EXPLORE_SQL-CC2927?style=for-the-badge)](sql_queries/)
[![Read Report](https://img.shields.io/badge/READ_REPORT-059669?style=for-the-badge)](reports/analysis_report.md)

</div>

---

<a name="summary"></a>
## 01 — Executive Summary

This project analyses 18 months of e-commerce orders to answer four questions:

- How much revenue do completed and shipped orders bring in?
- Which categories and countries contribute the most?
- Which customers buy again, and which are at risk?
- How many orders are completed or shipped?

> The data is synthetic, created with a fixed seed for practice. The results show the analysis method, not a real business.

## 02 — Business Performance

<div align="center">
<table>
<tr>
<td align="center" width="25%"><h3>$1.78M</h3><sub>Revenue</sub></td>
<td align="center" width="25%"><h3>$2,355</h3><sub>Average order value</sub></td>
<td align="center" width="25%"><h3>75.4%</h3><sub>Orders completed or shipped</sub></td>
<td align="center" width="25%"><h3>54.9%</h3><sub>Buyers with repeat orders</sub></td>
</tr>
</table>
</div>

1,000 orders, 500 customers and 50 products, January 2023 to July 2024.

## 03 — Findings

| Area | Finding |
|:---|:---|
| Categories | Clothing leads with $337,742, followed by Food with $315,244 |
| Countries | France ($262,438), India ($256,651) and the UK ($255,761) are close together |
| Customers | The top 20% of buyers bring 45.5% of revenue |
| Peak month | May 2024, about $160K |
| Order status | 16.2% of all orders are still pending |

**Customer segments (386 buyers)**

| Segment | Buyers | Share |
|:---|---:|---:|
| Potential (one order) | 174 | 45.1% |
| Loyal | 71 | 18.4% |
| At-Risk | 69 | 17.9% |
| Moderate | 50 | 13.0% |
| Champions | 22 | 5.7% |

<a name="dashboard"></a>
## 04 — Dashboard

The dashboard uses a warm ivory, rose and terracotta retail reporting theme across the static preview and interactive Plotly report. The generated HTML includes its Plotly runtime for offline viewing.

<div align="center">
<img src="images/dashboard_overview.png" width="100%" alt="Sales dashboard: key numbers, monthly revenue, categories, countries, customer segments and order status"/>
</div>

Running the project also creates an interactive Plotly dashboard at `output/dashboard_master.html`.

## 05 — Workflow

```mermaid
flowchart LR
    A[Generate data] --> B[Load CSV files]
    B --> C[Analyse with Pandas]
    C --> D[Report]
    C --> E[Dashboard]
```

## 06 — SQL Analytics

| File | Topics |
|:---|:---|
| [analysis_queries.sql](sql_queries/analysis_queries.sql) | Top customers and products, monthly trend, RFM, geography, order status, repeat rate |
| [advanced_queries.sql](sql_queries/advanced_queries.sql) | Churn, customer lifetime value, products bought together, order value over time |

## 07 — Repository Structure

```text
E-Commerce-Sales-Analytics/
├── assets/        banner
├── data/          data_generation.py and the CSV files it creates
├── images/        dashboard overview
├── reports/       analysis_report.md
├── sql_queries/   two SQL files
├── src/           loading, analysis, report and dashboard scripts
├── requirements.txt
└── README.md
```

## 08 — Getting Started

```bash
git clone https://github.com/Akash82945/E-Commerce-Sales-Analytics.git
cd E-Commerce-Sales-Analytics
pip install -r requirements.txt
python data/data_generation.py
python src/build_report.py
python src/create_dashboard.py
```

## 09 — Scope and Limitations

- The data is random, so differences between categories or countries have no business meaning.
- July 2024 contains only a few days of orders.
- The project has no cost data, so it does not measure profit.

---

<div align="center">

**Akash Kumar**

[![GitHub](https://img.shields.io/badge/GitHub-172B4D?style=for-the-badge&logo=github&logoColor=white)](https://github.com/Akash82945)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/akash82945)

[Back to Top](#top)

</div>
