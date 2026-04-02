-- ============================================================
-- Sales Performance Analysis Queries
-- Author: Ritik Soni
-- ============================================================

USE sales_db;

-- ─────────────────────────────────────────
-- 1. TOTAL KPIs
-- ─────────────────────────────────────────
SELECT
    COUNT(DISTINCT order_id)          AS total_orders,
    ROUND(SUM(quantity))              AS total_units_sold,
    ROUND(SUM(revenue) / 1e7, 2)     AS total_revenue_cr,
    ROUND(SUM(profit)  / 1e7, 2)     AS total_profit_cr,
    ROUND(AVG(profit_margin), 2)      AS avg_profit_margin_pct
FROM sales;


-- ─────────────────────────────────────────
-- 2. REVENUE & PROFIT BY QUARTER (YoY)
-- ─────────────────────────────────────────
SELECT
    quarter,
    ROUND(SUM(revenue) / 1e7, 2)     AS revenue_cr,
    ROUND(SUM(profit)  / 1e7, 2)     AS profit_cr,
    ROUND(AVG(profit_margin), 2)      AS avg_margin_pct,
    COUNT(DISTINCT order_id)          AS total_orders
FROM sales
GROUP BY quarter
ORDER BY quarter;


-- ─────────────────────────────────────────
-- 3. MONTHLY REVENUE TREND
-- ─────────────────────────────────────────
SELECT
    month,
    ROUND(SUM(revenue) / 1e6, 2)     AS revenue_lac,
    ROUND(SUM(profit)  / 1e6, 2)     AS profit_lac,
    ROUND(AVG(profit_margin), 2)      AS avg_margin
FROM sales
GROUP BY month
ORDER BY month;


-- ─────────────────────────────────────────
-- 4. REVENUE BY REGION
-- ─────────────────────────────────────────
SELECT
    region,
    ROUND(SUM(revenue) / 1e7, 2)     AS revenue_cr,
    ROUND(SUM(profit)  / 1e7, 2)     AS profit_cr,
    ROUND(AVG(profit_margin), 2)      AS avg_margin_pct,
    COUNT(DISTINCT order_id)          AS orders
FROM sales
GROUP BY region
ORDER BY revenue_cr DESC;


-- ─────────────────────────────────────────
-- 5. CATEGORY-WISE PERFORMANCE
-- ─────────────────────────────────────────
SELECT
    category,
    SUM(quantity)                     AS units_sold,
    ROUND(SUM(revenue) / 1e7, 2)     AS revenue_cr,
    ROUND(SUM(profit)  / 1e7, 2)     AS profit_cr,
    ROUND(AVG(profit_margin), 2)      AS avg_margin_pct,
    ROUND(SUM(revenue) * 100.0 /
        (SELECT SUM(revenue) FROM sales), 2) AS revenue_share_pct
FROM sales
GROUP BY category
ORDER BY revenue_cr DESC;


-- ─────────────────────────────────────────
-- 6. TOP 10 PRODUCTS BY REVENUE
-- ─────────────────────────────────────────
SELECT
    product,
    category,
    SUM(quantity)                     AS units_sold,
    ROUND(SUM(revenue) / 1e6, 2)     AS revenue_lac,
    ROUND(AVG(profit_margin), 2)      AS avg_margin_pct
FROM sales
GROUP BY product, category
ORDER BY revenue_lac DESC
LIMIT 10;


-- ─────────────────────────────────────────
-- 7. REGION x CATEGORY CROSS ANALYSIS
-- ─────────────────────────────────────────
SELECT
    region,
    category,
    ROUND(SUM(revenue) / 1e6, 2)     AS revenue_lac
FROM sales
GROUP BY region, category
ORDER BY region, revenue_lac DESC;


-- ─────────────────────────────────────────
-- 8. DISCOUNT IMPACT ANALYSIS
-- ─────────────────────────────────────────
SELECT
    discount_pct,
    COUNT(*)                          AS order_count,
    ROUND(SUM(revenue) / 1e6, 2)     AS revenue_lac,
    ROUND(AVG(profit_margin), 2)      AS avg_margin_pct
FROM sales
GROUP BY discount_pct
ORDER BY discount_pct;


-- ─────────────────────────────────────────
-- 9. WINDOW FUNCTION — MONTHLY RUNNING TOTAL
-- ─────────────────────────────────────────
SELECT
    month,
    ROUND(SUM(revenue) / 1e6, 2)     AS monthly_revenue_lac,
    ROUND(SUM(SUM(revenue)) OVER
        (ORDER BY month) / 1e7, 2)   AS cumulative_revenue_cr
FROM sales
GROUP BY month
ORDER BY month;


-- ─────────────────────────────────────────
-- 10. WINDOW FUNCTION — RANK PRODUCTS BY REVENUE PER CATEGORY
-- ─────────────────────────────────────────
SELECT
    category,
    product,
    ROUND(SUM(revenue) / 1e6, 2)     AS revenue_lac,
    RANK() OVER (PARTITION BY category
                 ORDER BY SUM(revenue) DESC) AS rank_in_category
FROM sales
GROUP BY category, product
ORDER BY category, rank_in_category;


-- ─────────────────────────────────────────
-- 11. Q3 DIP DEEP DIVE — CATEGORY BREAKDOWN
-- ─────────────────────────────────────────
SELECT
    quarter,
    category,
    ROUND(SUM(revenue) / 1e6, 2)     AS revenue_lac,
    ROUND(AVG(profit_margin), 2)      AS avg_margin
FROM sales
WHERE quarter IN ('Q2', 'Q3', 'Q4')
GROUP BY quarter, category
ORDER BY category, quarter;


-- ─────────────────────────────────────────
-- 12. MOM GROWTH USING LAG
-- ─────────────────────────────────────────
WITH monthly AS (
    SELECT
        month,
        ROUND(SUM(revenue) / 1e6, 2) AS revenue_lac
    FROM sales
    GROUP BY month
)
SELECT
    month,
    revenue_lac,
    LAG(revenue_lac) OVER (ORDER BY month) AS prev_month_lac,
    ROUND(
        (revenue_lac - LAG(revenue_lac) OVER (ORDER BY month))
        / LAG(revenue_lac) OVER (ORDER BY month) * 100
    , 2) AS mom_growth_pct
FROM monthly
ORDER BY month;
