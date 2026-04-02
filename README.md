# Sales Performance Dashboard — 2024
**Author:** Ritik Soni | Data Analyst

## Project Structure
```
sales_dashboard/
├── data/
│   └── sales_data.csv          ← 50,000 retail sales transactions
├── sql/
│   ├── 01_schema.sql           ← MySQL table schema
│   └── 02_analysis_queries.sql ← 12 analysis queries (incl. Window Functions, CTEs)
├── charts/
│   ├── 01_monthly_trend.png
│   ├── 02_quarterly_revenue.png
│   ├── 03_region_revenue.png
│   ├── 04_category_margin.png
│   ├── 05_top10_products.png
│   ├── 06_heatmap.png
│   ├── 07_discount_impact.png
│   └── 08_mom_growth.png
└── Sales_Performance_Dashboard.ipynb  ← Full Jupyter Notebook
```

## How to Run
1. Open `Sales_Performance_Dashboard.ipynb` in Jupyter or Google Colab
2. Run all cells top to bottom
3. For SQL: import `data/sales_data.csv` into MySQL and run `sql/` scripts

## Tech Stack
- Python (Pandas, NumPy, Matplotlib, Seaborn)
- SQL (MySQL — Joins, Aggregations, Window Functions, CTEs)
- Power BI (DAX, KPI Cards, Slicers, Drill-through)

## Key Findings
- Q3 revenue dipped ~15% vs Q2 (seasonal slowdown Jul–Sep)
- Electronics leads revenue share (~25%)
- 20% discounts erode profit margin by ~8 percentage points
- Q4 is strongest quarter driven by festive season (Nov–Dec)
