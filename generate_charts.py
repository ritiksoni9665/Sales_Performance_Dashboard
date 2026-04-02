import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
import warnings, os
warnings.filterwarnings('ignore')

# ── Style ──────────────────────────────────────────────────
sns.set_theme(style="whitegrid", palette="muted")
plt.rcParams.update({
    'figure.dpi': 130,
    'font.family': 'DejaVu Sans',
    'axes.titlesize': 13,
    'axes.titleweight': 'bold',
    'axes.titlepad': 12,
    'axes.labelsize': 11,
})
BLUE   = '#0E5484'
GREEN  = '#0F4539'
ORANGE = '#E07B39'
RED    = '#C0392B'
COLORS = ['#0E5484','#2ECC71','#E07B39','#9B59B6','#E74C3C']

OUT = '/home/claude/sales_dashboard/charts'
df = pd.read_csv('/home/claude/sales_dashboard/data/sales_data.csv')

# ─────────────────────────────────────────────────────────────
# 1. Monthly Revenue & Profit Trend
# ─────────────────────────────────────────────────────────────
monthly = df.groupby('month').agg(revenue=('revenue','sum'), profit=('profit','sum')).reset_index()
monthly['revenue_lac'] = monthly['revenue'] / 1e6
monthly['profit_lac']  = monthly['profit']  / 1e6
months_lbl = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']

fig, ax = plt.subplots(figsize=(12,5))
ax.fill_between(monthly['month'], monthly['revenue_lac'], alpha=0.15, color=BLUE)
ax.plot(monthly['month'], monthly['revenue_lac'], marker='o', color=BLUE, linewidth=2.5, label='Revenue (₹ Lac)', zorder=3)
ax.fill_between(monthly['month'], monthly['profit_lac'],  alpha=0.15, color=GREEN)
ax.plot(monthly['month'], monthly['profit_lac'],  marker='s', color=GREEN, linewidth=2.5, label='Profit (₹ Lac)',  zorder=3)

# Q3 shading
ax.axvspan(6.5, 9.5, alpha=0.08, color=RED, label='Q3 Dip')
ax.annotate('Q3 Revenue\nDip (↓15%)', xy=(8, monthly.loc[7,'revenue_lac']),
            xytext=(8, monthly.loc[7,'revenue_lac']+18),
            arrowprops=dict(arrowstyle='->', color=RED), color=RED, fontsize=9, ha='center')

ax.set_xticks(range(1,13)); ax.set_xticklabels(months_lbl)
ax.set_title('Monthly Revenue & Profit Trend — 2024')
ax.set_ylabel('Amount (₹ Lakhs)')
ax.legend(framealpha=0.9)
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x,_: f'₹{x:.0f}L'))
plt.tight_layout()
plt.savefig(f'{OUT}/01_monthly_trend.png'); plt.close()
print("Chart 1 done")

# ─────────────────────────────────────────────────────────────
# 2. Revenue by Quarter — Bar with % labels
# ─────────────────────────────────────────────────────────────
qtr = df.groupby('quarter')['revenue'].sum().reindex(['Q1','Q2','Q3','Q4'])
qtr_cr = qtr / 1e7

fig, ax = plt.subplots(figsize=(7,5))
bars = ax.bar(qtr_cr.index, qtr_cr.values,
              color=[BLUE,BLUE,RED,BLUE], edgecolor='white', linewidth=1.5, width=0.5)
for bar, val in zip(bars, qtr_cr.values):
    ax.text(bar.get_x()+bar.get_width()/2, bar.get_height()+0.3,
            f'₹{val:.1f} Cr', ha='center', va='bottom', fontsize=10, fontweight='bold')

ax.set_title('Quarterly Revenue Comparison — 2024')
ax.set_ylabel('Revenue (₹ Crores)')
ax.set_ylim(0, qtr_cr.max()*1.2)
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x,_: f'₹{x:.0f}Cr'))
ax.bar_label(ax.containers[0], labels=['', '', '⚠ Q3 Dip', ''], padding=18, fontsize=9, color=RED)
plt.tight_layout()
plt.savefig(f'{OUT}/02_quarterly_revenue.png'); plt.close()
print("Chart 2 done")

# ─────────────────────────────────────────────────────────────
# 3. Region-wise Revenue — Horizontal bar
# ─────────────────────────────────────────────────────────────
region = df.groupby('region')['revenue'].sum().sort_values() / 1e7
fig, ax = plt.subplots(figsize=(8,5))
bars = ax.barh(region.index, region.values,
               color=COLORS[:len(region)], edgecolor='white', height=0.55)
for bar, val in zip(bars, region.values):
    ax.text(val+0.1, bar.get_y()+bar.get_height()/2,
            f'₹{val:.1f} Cr', va='center', fontsize=10, fontweight='bold')
ax.set_title('Revenue by Region — 2024')
ax.set_xlabel('Revenue (₹ Crores)')
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x,_: f'₹{x:.0f}Cr'))
ax.set_xlim(0, region.max()*1.18)
plt.tight_layout()
plt.savefig(f'{OUT}/03_region_revenue.png'); plt.close()
print("Chart 3 done")

# ─────────────────────────────────────────────────────────────
# 4. Category Revenue + Margin — Dual axis
# ─────────────────────────────────────────────────────────────
cat = df.groupby('category').agg(revenue=('revenue','sum'), margin=('profit_margin','mean')).sort_values('revenue', ascending=False)
cat['revenue_cr'] = cat['revenue'] / 1e7
x = np.arange(len(cat))

fig, ax1 = plt.subplots(figsize=(10,5))
ax2 = ax1.twinx()
bars = ax1.bar(x, cat['revenue_cr'], color=COLORS, width=0.5, edgecolor='white')
ax2.plot(x, cat['margin'], marker='D', color=ORANGE, linewidth=2, markersize=8, label='Avg Margin %')
for bar, val in zip(bars, cat['revenue_cr']):
    ax1.text(bar.get_x()+bar.get_width()/2, bar.get_height()+0.1,
             f'₹{val:.1f}Cr', ha='center', va='bottom', fontsize=9, fontweight='bold')
ax1.set_xticks(x); ax1.set_xticklabels(cat.index, rotation=15)
ax1.set_title('Category Revenue vs Profit Margin')
ax1.set_ylabel('Revenue (₹ Crores)'); ax2.set_ylabel('Avg Profit Margin (%)')
ax2.set_ylim(0, 50); ax2.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x,_: f'{x:.0f}%'))
ax1.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x,_: f'₹{x:.0f}Cr'))
ax2.legend(loc='upper right')
plt.tight_layout()
plt.savefig(f'{OUT}/04_category_margin.png'); plt.close()
print("Chart 4 done")

# ─────────────────────────────────────────────────────────────
# 5. Top 10 Products by Revenue
# ─────────────────────────────────────────────────────────────
top10 = df.groupby('product')['revenue'].sum().sort_values(ascending=False).head(10) / 1e6
fig, ax = plt.subplots(figsize=(10,6))
colors_top = [BLUE if i < 3 else '#5B9BD5' for i in range(len(top10))]
bars = ax.barh(top10.index[::-1], top10.values[::-1], color=colors_top[::-1], height=0.6)
for bar, val in zip(bars, top10.values[::-1]):
    ax.text(val+0.3, bar.get_y()+bar.get_height()/2,
            f'₹{val:.1f}L', va='center', fontsize=9, fontweight='bold')
ax.set_title('Top 10 Products by Revenue — 2024')
ax.set_xlabel('Revenue (₹ Lakhs)')
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x,_: f'₹{x:.0f}L'))
plt.tight_layout()
plt.savefig(f'{OUT}/05_top10_products.png'); plt.close()
print("Chart 5 done")

# ─────────────────────────────────────────────────────────────
# 6. Region x Category Heatmap
# ─────────────────────────────────────────────────────────────
pivot = df.pivot_table(index='region', columns='category', values='revenue', aggfunc='sum') / 1e6
fig, ax = plt.subplots(figsize=(11,5))
sns.heatmap(pivot, annot=True, fmt='.0f', cmap='Blues',
            linewidths=0.5, linecolor='white',
            annot_kws={'size':9, 'weight':'bold'},
            cbar_kws={'label': 'Revenue (₹ Lakhs)'}, ax=ax)
ax.set_title('Region × Category Revenue Heatmap (₹ Lakhs)')
ax.set_xlabel('Category'); ax.set_ylabel('Region')
plt.tight_layout()
plt.savefig(f'{OUT}/06_heatmap.png'); plt.close()
print("Chart 6 done")

# ─────────────────────────────────────────────────────────────
# 7. Discount Impact on Profit Margin
# ─────────────────────────────────────────────────────────────
disc = df.groupby('discount_pct').agg(
    avg_margin=('profit_margin','mean'),
    order_count=('order_id','count')
).reset_index()
fig, ax1 = plt.subplots(figsize=(8,5))
ax2 = ax1.twinx()
ax1.bar(disc['discount_pct'].astype(str), disc['order_count'],
        color='#BDC3C7', width=0.5, label='Order Count')
ax2.plot(disc['discount_pct'].astype(str), disc['avg_margin'],
         marker='o', color=RED, linewidth=2.5, label='Avg Margin %')
ax1.set_title('Discount % Impact on Profit Margin')
ax1.set_xlabel('Discount (%)'); ax1.set_ylabel('Order Count'); ax2.set_ylabel('Avg Profit Margin (%)')
ax2.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x,_: f'{x:.0f}%'))
lines1, labels1 = ax1.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
ax1.legend(lines1+lines2, labels1+labels2, loc='upper right')
plt.tight_layout()
plt.savefig(f'{OUT}/07_discount_impact.png'); plt.close()
print("Chart 7 done")

# ─────────────────────────────────────────────────────────────
# 8. MoM Growth Rate
# ─────────────────────────────────────────────────────────────
monthly2 = df.groupby('month')['revenue'].sum().reset_index()
monthly2['mom_growth'] = monthly2['revenue'].pct_change() * 100
fig, ax = plt.subplots(figsize=(12,4))
colors_mom = [GREEN if v >= 0 else RED for v in monthly2['mom_growth'].fillna(0)]
ax.bar(monthly2['month'], monthly2['mom_growth'].fillna(0),
       color=colors_mom, width=0.6, edgecolor='white')
ax.axhline(0, color='black', linewidth=0.8, linestyle='--')
ax.set_xticks(range(1,13)); ax.set_xticklabels(months_lbl)
ax.set_title('Month-over-Month Revenue Growth Rate — 2024')
ax.set_ylabel('MoM Growth (%)')
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x,_: f'{x:.0f}%'))
plt.tight_layout()
plt.savefig(f'{OUT}/08_mom_growth.png'); plt.close()
print("Chart 8 done")

print("\nAll 8 charts generated successfully!")
