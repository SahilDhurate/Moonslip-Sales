USE moonslip;

-- Query 1: CTE, wo dishes jinka profit average se zyada hai
WITH dish AS (
    SELECT item_name, SUM(profit) AS profit
    FROM sales
    GROUP BY item_name
)
SELECT item_name, profit
FROM dish
WHERE profit > (SELECT AVG(profit) FROM dish)
ORDER BY profit DESC;

-- Query 2: RANK, quantity rank vs profit rank
WITH dish AS (
    SELECT item_name,
           SUM(quantity) AS qty,
           SUM(profit) AS profit
    FROM sales
    GROUP BY item_name
)
SELECT item_name,
       qty,
       RANK() OVER (ORDER BY qty DESC) AS qty_rank,
       profit,
       RANK() OVER (ORDER BY profit DESC) AS profit_rank
FROM dish
ORDER BY qty_rank;

-- Query 3: PARTITION BY, har outlet ki top 3 dishes
WITH d AS (
    SELECT outlet, item_name, SUM(quantity) AS qty
    FROM sales
    GROUP BY outlet, item_name
),
r AS (
    SELECT outlet, item_name, qty,
           RANK() OVER (PARTITION BY outlet ORDER BY qty DESC) AS rnk
    FROM d
)
SELECT outlet, item_name, qty, rnk
FROM r
WHERE rnk <= 3
ORDER BY outlet, rnk;

-- Query 4: Running total (cumulative revenue)
WITH daily AS (
    SELECT `date`, SUM(revenue) AS daily_revenue
    FROM sales
    GROUP BY `date`
)
SELECT `date`,
       daily_revenue,
       SUM(daily_revenue) OVER (ORDER BY `date`) AS running_total
FROM daily
ORDER BY `date`;

-- Query 5: LAG, month-over-month growth
WITH m AS (
    SELECT month_no, SUM(revenue) AS revenue
    FROM sales
    GROUP BY month_no
)
SELECT month_no,
       revenue,
       LAG(revenue) OVER (ORDER BY month_no) AS prev_month,
       ROUND((revenue - LAG(revenue) OVER (ORDER BY month_no)) * 100.0
             / LAG(revenue) OVER (ORDER BY month_no), 1) AS growth_pct
FROM m
ORDER BY month_no;

-- Query 6: Har outlet ka profit share (%)
SELECT outlet,
       SUM(profit) AS profit,
       ROUND(SUM(profit) * 100.0 / SUM(SUM(profit)) OVER (), 1) AS profit_share_pct
FROM sales
GROUP BY outlet
ORDER BY profit DESC;

-- Query 7: Menu engineering (Star / Plowhorse / Puzzle / Dog)
WITH d AS (
    SELECT item_name,
           SUM(quantity) AS qty,
           SUM(profit) * 1.0 / SUM(quantity) AS profit_per_unit
    FROM sales
    GROUP BY item_name
),
a AS (
    SELECT AVG(qty) AS avg_qty, AVG(profit_per_unit) AS avg_ppu
    FROM d
)
SELECT d.item_name,
       d.qty,
       ROUND(d.profit_per_unit, 1) AS profit_per_unit,
       CASE
           WHEN d.qty >= a.avg_qty AND d.profit_per_unit >= a.avg_ppu THEN 'Star'
           WHEN d.qty >= a.avg_qty AND d.profit_per_unit <  a.avg_ppu THEN 'Plowhorse'
           WHEN d.qty <  a.avg_qty AND d.profit_per_unit >= a.avg_ppu THEN 'Puzzle'
           ELSE 'Dog'
       END AS menu_class
FROM d CROSS JOIN a
ORDER BY d.qty DESC;