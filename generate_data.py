import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

np.random.seed(42)
random.seed(42)

regions    = ['North', 'South', 'East', 'West', 'Central']
categories = ['Electronics', 'Clothing', 'Furniture', 'Groceries', 'Sports']
products = {
    'Electronics': ['Laptop', 'Smartphone', 'Headphones', 'Tablet', 'Smart Watch'],
    'Clothing':    ['T-Shirt', 'Jeans', 'Jacket', 'Dress', 'Shoes'],
    'Furniture':   ['Chair', 'Table', 'Sofa', 'Bookshelf', 'Bed Frame'],
    'Groceries':   ['Rice (5kg)', 'Cooking Oil', 'Sugar', 'Flour', 'Pulses'],
    'Sports':      ['Cricket Bat', 'Football', 'Yoga Mat', 'Dumbbells', 'Badminton Set'],
}
base_prices = {
    'Laptop': 65000, 'Smartphone': 25000, 'Headphones': 3500, 'Tablet': 18000, 'Smart Watch': 8000,
    'T-Shirt': 599, 'Jeans': 1499, 'Jacket': 2499, 'Dress': 1799, 'Shoes': 2999,
    'Chair': 5999, 'Table': 8999, 'Sofa': 24999, 'Bookshelf': 6999, 'Bed Frame': 18999,
    'Rice (5kg)': 350, 'Cooking Oil': 180, 'Sugar': 50, 'Flour': 80, 'Pulses': 120,
    'Cricket Bat': 1299, 'Football': 799, 'Yoga Mat': 699, 'Dumbbells': 1599, 'Badminton Set': 999,
}

# Seasonal multipliers per month (Q3 = months 7,8,9 → dip)
seasonal = {1:1.05,2:1.02,3:1.08,4:1.10,5:1.12,6:1.15,
            7:0.82,8:0.78,9:0.80,10:1.18,11:1.35,12:1.40}

rows = []
start_date = datetime(2024, 1, 1)
end_date   = datetime(2024, 12, 31)

for i in range(50000):
    date = start_date + timedelta(days=random.randint(0, (end_date - start_date).days))
    region   = random.choice(regions)
    category = random.choice(categories)
    product  = random.choice(products[category])
    qty      = random.randint(1, 10)
    price    = base_prices[product] * seasonal[date.month] * np.random.uniform(0.92, 1.08)
    discount = random.choice([0, 0, 0, 5, 10, 15, 20])
    revenue  = round(qty * price * (1 - discount/100), 2)
    cost     = round(revenue * np.random.uniform(0.55, 0.72), 2)
    profit   = round(revenue - cost, 2)

    rows.append({
        'order_id':    f'ORD{100000+i}',
        'date':        date.strftime('%Y-%m-%d'),
        'month':       date.month,
        'quarter':     f'Q{(date.month-1)//3+1}',
        'year':        date.year,
        'region':      region,
        'category':    category,
        'product':     product,
        'quantity':    qty,
        'unit_price':  round(price, 2),
        'discount_pct':discount,
        'revenue':     revenue,
        'cost':        cost,
        'profit':      profit,
        'profit_margin': round((profit/revenue)*100, 2) if revenue > 0 else 0,
    })

df = pd.DataFrame(rows)
df.to_csv('/home/claude/sales_dashboard/data/sales_data.csv', index=False)
print(f"Generated {len(df)} rows")
print(df.head(3))
print("\nRevenue by Quarter:")
print(df.groupby('quarter')['revenue'].sum().apply(lambda x: f"₹{x/1e7:.2f} Cr"))
