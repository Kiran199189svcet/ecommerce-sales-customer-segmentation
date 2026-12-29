-- E-commerce Sales and Customer Segmentation
-- Dataset: synthetic e-commerce data
-- Revenue is calculated after discount and focuses on Delivered orders
-- unless the analysis explicitly examines all order statuses.

-- 1. Overall sales KPIs
SELECT
  ROUND(SUM(oi.quantity * oi.unit_price * (1 - oi.discount)), 2) AS total_revenue,
  COUNT(DISTINCT o.order_id) AS total_orders,
  ROUND(
    SUM(oi.quantity * oi.unit_price * (1 - oi.discount))
    / COUNT(DISTINCT o.order_id), 2
  ) AS average_order_value
FROM orders o
JOIN order_items oi ON o.order_id = oi.order_id
WHERE o.status = 'Delivered';

-- 2. Revenue by product category
SELECT
  p.category,
  ROUND(SUM(oi.quantity * oi.unit_price * (1 - oi.discount)), 2) AS revenue
FROM orders o
JOIN order_items oi ON o.order_id = oi.order_id
JOIN products p ON oi.product_id = p.product_id
WHERE o.status = 'Delivered'
GROUP BY p.category
ORDER BY revenue DESC;

-- 3. Monthly revenue
SELECT
  substr(o.order_date, 1, 7) AS month,
  ROUND(SUM(oi.quantity * oi.unit_price * (1 - oi.discount)), 2) AS monthly_revenue
FROM orders o
JOIN order_items oi ON o.order_id = oi.order_id
WHERE o.status = 'Delivered'
GROUP BY substr(o.order_date, 1, 7)
ORDER BY month;

-- 4. Top 10 customers by revenue
SELECT
  c.customer_id,
  c.customer_name,
  ROUND(SUM(oi.quantity * oi.unit_price * (1 - oi.discount)), 2) AS revenue
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
JOIN order_items oi ON o.order_id = oi.order_id
WHERE o.status = 'Delivered'
GROUP BY c.customer_id, c.customer_name
ORDER BY revenue DESC
LIMIT 10;

-- 5. Rank categories within each city using a window function
WITH city_category AS (
  SELECT
    c.city,
    p.category,
    SUM(oi.quantity * oi.unit_price * (1 - oi.discount)) AS revenue
  FROM customers c
  JOIN orders o ON c.customer_id = o.customer_id
  JOIN order_items oi ON o.order_id = oi.order_id
  JOIN products p ON oi.product_id = p.product_id
  WHERE o.status = 'Delivered'
  GROUP BY c.city, p.category
)
SELECT
  city,
  category,
  ROUND(revenue, 2) AS revenue,
  DENSE_RANK() OVER (PARTITION BY city ORDER BY revenue DESC) AS category_rank
FROM city_category
ORDER BY city, category_rank;

-- 6. Repeat customer analysis
-- Shows customers who placed more than one order.
SELECT
  c.customer_id,
  c.customer_name,
  COUNT(DISTINCT o.order_id) AS total_orders
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
GROUP BY c.customer_id, c.customer_name
HAVING COUNT(DISTINCT o.order_id) > 1
ORDER BY total_orders DESC;

-- 7. Order status analysis
-- Includes every status so cancellations and returns are visible.
SELECT
  o.status,
  COUNT(DISTINCT o.order_id) AS order_count,
  ROUND(
    100.0 * COUNT(DISTINCT o.order_id)
    / (SELECT COUNT(*) FROM orders), 2
  ) AS percentage_of_orders
FROM orders o
GROUP BY o.status
ORDER BY order_count DESC;

-- 8. Best-selling products by quantity
SELECT
  p.product_id,
  p.product_name,
  SUM(oi.quantity) AS units_sold,
  ROUND(SUM(oi.quantity * oi.unit_price * (1 - oi.discount)), 2) AS revenue
FROM orders o
JOIN order_items oi ON o.order_id = oi.order_id
JOIN products p ON oi.product_id = p.product_id
WHERE o.status = 'Delivered'
GROUP BY p.product_id, p.product_name
ORDER BY units_sold DESC
LIMIT 10;

-- 9. Rank customers by delivered revenue using RANK()
WITH customer_revenue AS (
  SELECT
    c.customer_id,
    c.customer_name,
    SUM(oi.quantity * oi.unit_price * (1 - oi.discount)) AS revenue
  FROM customers c
  JOIN orders o ON c.customer_id = o.customer_id
  JOIN order_items oi ON o.order_id = oi.order_id
  WHERE o.status = 'Delivered'
  GROUP BY c.customer_id, c.customer_name
)
SELECT
  customer_id,
  customer_name,
  ROUND(revenue, 2) AS revenue,
  RANK() OVER (ORDER BY revenue DESC) AS revenue_rank
FROM customer_revenue
ORDER BY revenue_rank;

-- 10. Month-over-month revenue growth
-- LAG() compares each month's revenue with the previous month.
WITH monthly_sales AS (
  SELECT
    substr(o.order_date, 1, 7) AS month,
    SUM(oi.quantity * oi.unit_price * (1 - oi.discount)) AS revenue
  FROM orders o
  JOIN order_items oi ON o.order_id = oi.order_id
  WHERE o.status = 'Delivered'
  GROUP BY substr(o.order_date, 1, 7)
),
sales_with_previous_month AS (
  SELECT
    month,
    revenue,
    LAG(revenue) OVER (ORDER BY month) AS previous_month_revenue
  FROM monthly_sales
)
SELECT
  month,
  ROUND(revenue, 2) AS revenue,
  ROUND(previous_month_revenue, 2) AS previous_month_revenue,
  ROUND(
    100.0 * (revenue - previous_month_revenue) / previous_month_revenue, 2
  ) AS month_over_month_growth_percent
FROM sales_with_previous_month
ORDER BY month;
