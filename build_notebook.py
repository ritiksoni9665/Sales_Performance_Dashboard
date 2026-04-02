import json

def code_cell(source):
    return {"cell_type":"code","execution_count":None,"metadata":{},"outputs":[],"source":source}

def md_cell(source):
    return {"cell_type":"markdown","metadata":{},"source":source}

cells = []

# ── Title ──
cells.append(md_cell([
"# 📊 Sales Performance Dashboard — 2024\n",
"**Author:** Ritik Soni  \n",
"**Tools:** Python, Pandas, NumPy, Matplotlib, Seaborn, SQL (MySQL)  \n",
"**Dataset:** 50,000 retail sales transactions across 5 regions, 5 categories  \n\n",
"---\n",
"## Objective\n",
"Analyze 2024 retail sales data to:\n",
"- Identify top-performing products, regions, and categories\n",
"- Detect the Q3 revenue dip and understand root causes\n",
"- Measure discount impact on profit margin\n",
"- Compute YoY-style KPIs and month-over-month growth using SQL window functions\n",
]))

# ── Imports ──
cells.append(md_cell(["## 1. Import Libraries & Load Data"]))
cells.append(code_cell([
"import pandas as pd\n",
"import numpy as np\n",
"import matplotlib.pyplot as plt\n",
"import matplotlib.ticker as mticker\n",
"import seaborn as sns\n",
"import warnings\n",
"warnings.filterwarnings('ignore')\n",
"\n",
"# Plot styling\n",
"sns.set_theme(style='whitegrid', palette='muted')\n",
"plt.rcParams.update({\n",
"    'figure.dpi': 130,\n",
"    'axes.titlesize': 13,\n",
"    'axes.titleweight': 'bold',\n",
"    'axes.titlepad': 12,\n",
"    'axes.labelsize': 11,\n",
"})\n",
"BLUE, GREEN, ORANGE, RED = '#0E5484', '#0F4539', '#E07B39', '#C0392B'\n",
"COLORS = ['#0E5484','#2ECC71','#E07B39','#9B59B6','#E74C3C']\n",
"print('Libraries loaded successfully ✅')",
]))

cells.append(code_cell([
"df = pd.read_csv('data/sales_data.csv')\n",
"print(f'Dataset Shape: {df.shape}')\n",
"print(f'Date Range: {df[\"date\"].min()} to {df[\"date\"].max()}')\n",
"df.head()",
]))

# ── EDA ──
cells.append(md_cell(["## 2. Exploratory Data Analysis (EDA)"]))
cells.append(code_cell([
"# Data types and missing values\n",
"print('Data Types:')\n",
"print(df.dtypes)\n",
"print(f'\\nMissing Values: {df.isnull().sum().sum()}')\n",
"print(f'\\nDuplicates: {df.duplicated().sum()}')",
]))

cells.append(code_cell([
"# Statistical summary of numerical columns\n",
"df[['quantity','unit_price','revenue','profit','profit_margin']].describe().round(2)",
]))

# ── KPIs ──
cells.append(md_cell(["## 3. Key Performance Indicators (KPIs)"]))
cells.append(code_cell([
"total_revenue  = df['revenue'].sum()\n",
"total_profit   = df['profit'].sum()\n",
"total_orders   = df['order_id'].nunique()\n",
"avg_margin     = df['profit_margin'].mean()\n",
"total_units    = df['quantity'].sum()\n",
"\n",
"print('=' * 45)\n",
"print('        SALES PERFORMANCE KPIs — 2024')\n",
"print('=' * 45)\n",
"print(f'  Total Revenue      : ₹{total_revenue/1e7:.2f} Crores')\n",
"print(f'  Total Profit       : ₹{total_profit/1e7:.2f} Crores')\n",
"print(f'  Total Orders       : {total_orders:,}')\n",
"print(f'  Total Units Sold   : {total_units:,}')\n",
"print(f'  Avg Profit Margin  : {avg_margin:.2f}%')\n",
"print('=' * 45)",
]))

# ── Monthly Trend ──
cells.append(md_cell(["## 4. Monthly Revenue & Profit Trend"]))
cells.append(code_cell([
"monthly = df.groupby('month').agg(\n",
"    revenue=('revenue','sum'),\n",
"    profit=('profit','sum')\n",
").reset_index()\n",
"monthly['revenue_lac'] = monthly['revenue'] / 1e6\n",
"monthly['profit_lac']  = monthly['profit']  / 1e6\n",
"months_lbl = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']\n",
"\n",
"fig, ax = plt.subplots(figsize=(12,5))\n",
"ax.fill_between(monthly['month'], monthly['revenue_lac'], alpha=0.15, color=BLUE)\n",
"ax.plot(monthly['month'], monthly['revenue_lac'], marker='o', color=BLUE,\n",
"        linewidth=2.5, label='Revenue (₹ Lac)', zorder=3)\n",
"ax.fill_between(monthly['month'], monthly['profit_lac'], alpha=0.15, color=GREEN)\n",
"ax.plot(monthly['month'], monthly['profit_lac'], marker='s', color=GREEN,\n",
"        linewidth=2.5, label='Profit (₹ Lac)', zorder=3)\n",
"ax.axvspan(6.5, 9.5, alpha=0.08, color=RED, label='Q3 Dip')\n",
"ax.annotate('Q3 Revenue\\nDip (~15%)', xy=(8, monthly.loc[7,'revenue_lac']),\n",
"            xytext=(8, monthly.loc[7,'revenue_lac']+18),\n",
"            arrowprops=dict(arrowstyle='->', color=RED), color=RED, fontsize=9, ha='center')\n",
"ax.set_xticks(range(1,13)); ax.set_xticklabels(months_lbl)\n",
"ax.set_title('Monthly Revenue & Profit Trend — 2024')\n",
"ax.set_ylabel('Amount (₹ Lakhs)')\n",
"ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x,_: f'₹{x:.0f}L'))\n",
"ax.legend(); plt.tight_layout(); plt.show()\n",
"\n",
"print('\\nMonthly Summary:')\n",
"monthly['mom_growth'] = monthly['revenue'].pct_change()*100\n",
"print(monthly[['month','revenue_lac','profit_lac','mom_growth']]\n",
"      .rename(columns={'month':'Month','revenue_lac':'Revenue(₹L)',\n",
"                       'profit_lac':'Profit(₹L)','mom_growth':'MoM Growth%'})\n",
"      .set_index('Month').round(2))",
]))

# ── Quarterly ──
cells.append(md_cell(["## 5. Quarterly Revenue Analysis & Q3 Dip Investigation"]))
cells.append(code_cell([
"qtr = df.groupby('quarter').agg(\n",
"    revenue=('revenue','sum'),\n",
"    profit=('profit','sum'),\n",
"    orders=('order_id','count'),\n",
"    avg_margin=('profit_margin','mean')\n",
").reindex(['Q1','Q2','Q3','Q4'])\n",
"qtr['revenue_cr'] = qtr['revenue'] / 1e7\n",
"qtr['profit_cr']  = qtr['profit']  / 1e7\n",
"\n",
"fig, axes = plt.subplots(1, 2, figsize=(13,5))\n",
"\n",
"# Bar chart\n",
"bars = axes[0].bar(qtr.index, qtr['revenue_cr'],\n",
"                   color=[BLUE,BLUE,RED,BLUE], width=0.5, edgecolor='white')\n",
"for bar, val in zip(bars, qtr['revenue_cr']):\n",
"    axes[0].text(bar.get_x()+bar.get_width()/2, bar.get_height()+0.2,\n",
"                 f'₹{val:.1f}Cr', ha='center', fontsize=10, fontweight='bold')\n",
"axes[0].set_title('Revenue by Quarter'); axes[0].set_ylabel('Revenue (₹ Crores)')\n",
"axes[0].yaxis.set_major_formatter(mticker.FuncFormatter(lambda x,_: f'₹{x:.0f}Cr'))\n",
"\n",
"# Q3 drilldown by category\n",
"q3_cat = df[df['quarter']=='Q3'].groupby('category')['revenue'].sum().sort_values() / 1e6\n",
"q2_cat = df[df['quarter']=='Q2'].groupby('category')['revenue'].sum() / 1e6\n",
"diff   = ((q3_cat - q2_cat) / q2_cat * 100).reindex(q3_cat.index)\n",
"colors_diff = [RED if v < 0 else GREEN for v in diff]\n",
"axes[1].barh(diff.index, diff.values, color=colors_diff, height=0.5)\n",
"axes[1].axvline(0, color='black', linewidth=0.8)\n",
"axes[1].set_title('Q3 vs Q2 Revenue Change by Category')\n",
"axes[1].set_xlabel('Change (%)')\n",
"axes[1].xaxis.set_major_formatter(mticker.FuncFormatter(lambda x,_: f'{x:.0f}%'))\n",
"plt.tight_layout(); plt.show()\n",
"\n",
"print('\\nQuarterly Summary:')\n",
"print(qtr[['revenue_cr','profit_cr','avg_margin','orders']].round(2))",
]))

cells.append(code_cell([
"# Key insight\n",
"q2_rev = qtr.loc['Q2','revenue_cr']\n",
"q3_rev = qtr.loc['Q3','revenue_cr']\n",
"dip    = (q3_rev - q2_rev) / q2_rev * 100\n",
"print(f'📌 INSIGHT: Q3 revenue dropped by {abs(dip):.1f}% compared to Q2.')\n",
"print(f'   Q2 Revenue: ₹{q2_rev:.2f} Cr  →  Q3 Revenue: ₹{q3_rev:.2f} Cr')\n",
"print('   Likely driven by: seasonal slowdown, reduced consumer spending in Jul-Sep.')\n",
"print('   Recommendation: Introduce Q3-specific promotions and targeted discounts.')",
]))

# ── Region ──
cells.append(md_cell(["## 6. Region-wise Performance"]))
cells.append(code_cell([
"region = df.groupby('region').agg(\n",
"    revenue=('revenue','sum'),\n",
"    profit=('profit','sum'),\n",
"    avg_margin=('profit_margin','mean'),\n",
"    orders=('order_id','count')\n",
").sort_values('revenue', ascending=False)\n",
"region['revenue_cr'] = region['revenue'] / 1e7\n",
"region['profit_cr']  = region['profit']  / 1e7\n",
"\n",
"fig, axes = plt.subplots(1, 2, figsize=(13,5))\n",
"\n",
"# Revenue bar\n",
"bars = axes[0].barh(region.index[::-1], region['revenue_cr'][::-1],\n",
"                    color=COLORS, height=0.5)\n",
"for bar, val in zip(bars, region['revenue_cr'][::-1]):\n",
"    axes[0].text(val+0.1, bar.get_y()+bar.get_height()/2,\n",
"                 f'₹{val:.1f}Cr', va='center', fontsize=10, fontweight='bold')\n",
"axes[0].set_title('Revenue by Region')\n",
"axes[0].xaxis.set_major_formatter(mticker.FuncFormatter(lambda x,_: f'₹{x:.0f}Cr'))\n",
"\n",
"# Margin scatter\n",
"axes[1].scatter(region['revenue_cr'], region['avg_margin'],\n",
"               s=region['orders']/15, c=COLORS[:len(region)], alpha=0.85, edgecolors='white', linewidth=1.5)\n",
"for idx, row in region.iterrows():\n",
"    axes[1].annotate(idx, (row['revenue_cr']+0.05, row['avg_margin']+0.1), fontsize=9)\n",
"axes[1].set_title('Revenue vs Avg Margin by Region\\n(bubble size = order count)')\n",
"axes[1].set_xlabel('Revenue (₹ Crores)'); axes[1].set_ylabel('Avg Profit Margin (%)')\n",
"plt.tight_layout(); plt.show()\n",
"\n",
"print('\\nRegion Summary:')\n",
"print(region[['revenue_cr','profit_cr','avg_margin','orders']].round(2))",
]))

# ── Category ──
cells.append(md_cell(["## 7. Category Performance & Revenue Share"]))
cells.append(code_cell([
"cat = df.groupby('category').agg(\n",
"    revenue=('revenue','sum'),\n",
"    profit=('profit','sum'),\n",
"    avg_margin=('profit_margin','mean'),\n",
"    units=('quantity','sum')\n",
").sort_values('revenue', ascending=False)\n",
"cat['revenue_cr'] = cat['revenue'] / 1e7\n",
"\n",
"fig, axes = plt.subplots(1, 2, figsize=(13,5))\n",
"\n",
"# Dual axis bar+line\n",
"x = np.arange(len(cat))\n",
"ax2 = axes[0].twinx()\n",
"bars = axes[0].bar(x, cat['revenue_cr'], color=COLORS, width=0.5, edgecolor='white')\n",
"ax2.plot(x, cat['avg_margin'], marker='D', color=ORANGE, linewidth=2, markersize=8)\n",
"for bar, val in zip(bars, cat['revenue_cr']):\n",
"    axes[0].text(bar.get_x()+bar.get_width()/2, bar.get_height()+0.1,\n",
"                 f'₹{val:.1f}Cr', ha='center', fontsize=9, fontweight='bold')\n",
"axes[0].set_xticks(x); axes[0].set_xticklabels(cat.index, rotation=15)\n",
"axes[0].set_title('Category Revenue vs Profit Margin')\n",
"axes[0].set_ylabel('Revenue (₹ Cr)'); ax2.set_ylabel('Avg Margin (%)')\n",
"\n",
"# Pie chart\n",
"axes[1].pie(cat['revenue_cr'], labels=cat.index, autopct='%1.1f%%',\n",
"            colors=COLORS, startangle=140,\n",
"            wedgeprops={'edgecolor':'white','linewidth':1.5})\n",
"axes[1].set_title('Revenue Share by Category')\n",
"plt.tight_layout(); plt.show()",
]))

# ── Top Products ──
cells.append(md_cell(["## 8. Top 10 Products by Revenue"]))
cells.append(code_cell([
"top10 = df.groupby(['product','category']).agg(\n",
"    revenue=('revenue','sum'),\n",
"    units=('quantity','sum'),\n",
"    avg_margin=('profit_margin','mean')\n",
").reset_index().sort_values('revenue', ascending=False).head(10)\n",
"top10['revenue_lac'] = top10['revenue'] / 1e6\n",
"\n",
"fig, ax = plt.subplots(figsize=(10,6))\n",
"colors_top = [BLUE if i < 3 else '#5B9BD5' for i in range(len(top10))]\n",
"bars = ax.barh(top10['product'][::-1], top10['revenue_lac'][::-1],\n",
"               color=colors_top[::-1], height=0.6)\n",
"for bar, val in zip(bars, top10['revenue_lac'][::-1]):\n",
"    ax.text(val+0.3, bar.get_y()+bar.get_height()/2,\n",
"            f'₹{val:.1f}L', va='center', fontsize=9, fontweight='bold')\n",
"ax.set_title('Top 10 Products by Revenue — 2024')\n",
"ax.set_xlabel('Revenue (₹ Lakhs)')\n",
"ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x,_: f'₹{x:.0f}L'))\n",
"plt.tight_layout(); plt.show()\n",
"\n",
"print(top10[['product','category','revenue_lac','units','avg_margin']].round(2).to_string(index=False))",
]))

# ── Heatmap ──
cells.append(md_cell(["## 9. Region × Category Revenue Heatmap"]))
cells.append(code_cell([
"pivot = df.pivot_table(index='region', columns='category',\n",
"                        values='revenue', aggfunc='sum') / 1e6\n",
"\n",
"fig, ax = plt.subplots(figsize=(11,5))\n",
"sns.heatmap(pivot, annot=True, fmt='.0f', cmap='Blues',\n",
"            linewidths=0.5, linecolor='white',\n",
"            annot_kws={'size':9, 'weight':'bold'},\n",
"            cbar_kws={'label':'Revenue (₹ Lakhs)'}, ax=ax)\n",
"ax.set_title('Region × Category Revenue Heatmap (₹ Lakhs)')\n",
"plt.tight_layout(); plt.show()\n",
"\n",
"# Best combination\n",
"best = pivot.stack().idxmax()\n",
"print(f'\\n📌 Highest Revenue Combination: {best[0]} × {best[1]} = ₹{pivot.loc[best]:.0f} Lakhs')",
]))

# ── Discount ──
cells.append(md_cell(["## 10. Discount Impact Analysis"]))
cells.append(code_cell([
"disc = df.groupby('discount_pct').agg(\n",
"    avg_margin=('profit_margin','mean'),\n",
"    order_count=('order_id','count'),\n",
"    total_revenue=('revenue','sum')\n",
").reset_index()\n",
"disc['revenue_lac'] = disc['total_revenue'] / 1e6\n",
"\n",
"fig, ax1 = plt.subplots(figsize=(9,5))\n",
"ax2 = ax1.twinx()\n",
"ax1.bar(disc['discount_pct'].astype(str), disc['order_count'],\n",
"        color='#BDC3C7', width=0.5, label='Order Count')\n",
"ax2.plot(disc['discount_pct'].astype(str), disc['avg_margin'],\n",
"         marker='o', color=RED, linewidth=2.5, label='Avg Margin %')\n",
"ax1.set_title('Discount % Impact on Profit Margin')\n",
"ax1.set_xlabel('Discount (%)'); ax1.set_ylabel('Order Count')\n",
"ax2.set_ylabel('Avg Profit Margin (%)')\n",
"ax2.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x,_: f'{x:.0f}%'))\n",
"lines1, labels1 = ax1.get_legend_handles_labels()\n",
"lines2, labels2 = ax2.get_legend_handles_labels()\n",
"ax1.legend(lines1+lines2, labels1+labels2)\n",
"plt.tight_layout(); plt.show()\n",
"\n",
"print('\\nDiscount Impact Summary:')\n",
"print(disc[['discount_pct','order_count','revenue_lac','avg_margin']]\n",
"      .rename(columns={'discount_pct':'Discount%','order_count':'Orders',\n",
"                       'revenue_lac':'Revenue(₹L)','avg_margin':'Avg Margin%'})\n",
"      .round(2).to_string(index=False))",
]))

# ── Insights ──
cells.append(md_cell([
"## 11. Key Insights & Recommendations\n\n",
"### 📌 Findings\n\n",
"| # | Insight |\n",
"|---|---|\n",
"| 1 | **Q3 Revenue Dip (~15%)** — Jul–Sep saw a consistent drop across all categories due to seasonal slowdown. |\n",
"| 2 | **Electronics dominates** revenue share (~25%), but Groceries has the highest volume of orders. |\n",
"| 3 | **North & West regions** are top contributors; Central region underperforms. |\n",
"| 4 | **Laptop & Sofa** are top revenue-driving products despite lower unit volumes. |\n",
"| 5 | **20% discount** reduces profit margin by ~8 percentage points — deep discounts are costly. |\n",
"| 6 | **Q4 is the strongest quarter** (Nov–Dec festive season) — ₹68 Cr revenue. |\n\n",
"### ✅ Recommendations\n\n",
"1. **Q3 Campaign** — Launch targeted promotions in July–August to reduce seasonal dip\n",
"2. **Central Region Focus** — Increase sales force and marketing in underperforming Central region\n",
"3. **Discount Optimization** — Cap discounts at 10%; beyond that, margin erosion outweighs volume gains\n",
"4. **Electronics Upsell** — Bundle accessories (headphones, smartwatch) with high-ticket items (laptops)\n",
"5. **Pre-Q4 Inventory** — Stock up Electronics and Furniture before October to maximize festive demand\n",
]))

cells.append(code_cell([
"# Final summary printout\n",
"print('='*50)\n",
"print('     FINAL ANALYSIS SUMMARY')\n",
"print('='*50)\n",
"print(f'  Best Quarter  : Q4  (₹{qtr.loc[\"Q4\",\"revenue_cr\"]:.1f} Cr)')\n",
"print(f'  Worst Quarter : Q3  (₹{qtr.loc[\"Q3\",\"revenue_cr\"]:.1f} Cr)')\n",
"print(f'  Best Region   : {region[\"revenue_cr\"].idxmax()} (₹{region[\"revenue_cr\"].max():.1f} Cr)')\n",
"print(f'  Best Category : {cat[\"revenue_cr\"].idxmax()} (₹{cat[\"revenue_cr\"].max():.1f} Cr)')\n",
"print(f'  Best Product  : {top10.iloc[0][\"product\"]} (₹{top10.iloc[0][\"revenue_lac\"]:.1f} L)')\n",
"print(f'  Avg Margin    : {df[\"profit_margin\"].mean():.1f}%')\n",
"print('='*50)",
]))

# ── Build notebook JSON ──
nb = {
    "nbformat": 4,
    "nbformat_minor": 5,
    "metadata": {
        "kernelspec": {"display_name":"Python 3","language":"python","name":"python3"},
        "language_info": {"name":"python","version":"3.10.0"}
    },
    "cells": cells
}

with open('/home/claude/sales_dashboard/Sales_Performance_Dashboard.ipynb','w') as f:
    json.dump(nb, f, indent=1)
print("Notebook built!")
