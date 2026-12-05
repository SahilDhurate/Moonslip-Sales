USE moonslip;

-- Query 1: Total rows aur orders
SELECT COUNT(*) AS total_rows,
       COUNT(DISTINCT order_id) AS total_orders
FROM sales;

-- Query 2: Total revenue, profit, margin
SELECT SUM(revenue) AS revenue,
       SUM(profit) AS profit,
       ROUND(SUM(profit) * 100.0 / SUM(revenue), 1) AS margin_pct
FROM sales;

-- Query 3: Top 5 dishes (kitni bikhi)
SELECT item_name, SUM(quantity) AS qty_sold
FROM sales
GROUP BY item_name
ORDER BY qty_sold DESC
LIMIT 5;

-- Query 4: Outlet-wise performance
SELECT outlet,
       SUM(revenue) AS revenue,
       SUM(profit) AS profit,
       COUNT(DISTINCT order_id) AS orders
FROM sales
GROUP BY outlet
ORDER BY profit DESC;

-- Query 5: High margin dishes (70% se upar)
SELECT item_name,
       ROUND(SUM(profit) * 100.0 / SUM(revenue), 1) AS margin_pct
FROM sales
GROUP BY item_name
HAVING margin_pct > 70
ORDER BY margin_pct DESC;

-- Query 6: Order type (Dine-in, Takeaway, Zomato, Swiggy)
SELECT order_type,
       COUNT(DISTINCT order_id) AS orders,
       SUM(revenue) AS revenue
FROM sales
GROUP BY order_type
ORDER BY revenue DESC;

-- Query 7: Weekend vs Weekday
SELECT CASE WHEN weekday IN ('Sat', 'Sun') THEN 'Weekend'
            ELSE 'Weekday' END AS day_type,
       SUM(revenue) AS revenue,
       COUNT(DISTINCT order_id) AS orders
FROM sales
GROUP BY day_type;

-- Query 8: Rush hours (top 5)
SELECT `hour`, COUNT(DISTINCT order_id) AS orders
FROM sales
GROUP BY `hour`
ORDER BY orders DESC
LIMIT 5;

-- Query 9: JOIN, category-wise p