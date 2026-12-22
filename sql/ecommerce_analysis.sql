SELECT
  SUM(Sales) AS total_revenue,
  COUNT(DISTINCT Order_ID) AS total_orders
FROM ecommerce_sales;

-- Total units sold
SELECT SUM(Quantity) AS total_units_sold FROM ecommerce_sales;

-- Average order value (AOV) - order-level aggregation to avoid double-counting
WITH order_revenue AS (
  SELECT Order_ID, SUM(Sales) AS order_total
  FROM ecommerce_sales
  GROUP BY Order_ID
)
SELECT
  AVG(order_total) AS average_order_value
FROM order_revenue;


SELECT
  Category,
  SUM(Sales) AS revenue
FROM ecommerce_sales
GROUP BY Category
ORDER BY revenue DESC;


SELECT
  Product,
  SUM(Sales) AS revenue
FROM ecommerce_sales
GROUP BY Product
ORDER BY revenue DESC
LIMIT 10;

SELECT
  Region,
  SUM(Sales) AS revenue
FROM ecommerce_sales
GROUP BY Region
ORDER BY revenue DESC
LIMIT 5;

SELECT
  DATE_FORMAT(Order_Date, '%Y-%m') AS year_month,
  SUM(Sales) AS revenue
FROM ecommerce_sales
WHERE Order_Date IS NOT NULL
GROUP BY year_month
ORDER BY year_month;

SELECT
  Payment_Method,
  SUM(Sales) AS revenue
FROM ecommerce_sales
GROUP BY Payment_Method
ORDER BY revenue DESC;

-- Unique customers
SELECT COUNT(DISTINCT Customer_ID) AS unique_customers FROM ecommerce_sales;

-- Customer order counts and revenue (top customers)
SELECT
  Customer_ID,
  COUNT(DISTINCT Order_ID) AS orders_count,
  SUM(Sales) AS revenue
FROM ecommerce_sales
GROUP BY Customer_ID
ORDER BY orders_count DESC, revenue DESC
LIMIT 20;

SELECT
  Customer_ID,
  COUNT(DISTINCT Order_ID) AS orders_count
FROM ecommerce_sales
GROUP BY Customer_ID
HAVING orders_count > 1
ORDER BY orders_count DESC;

WITH order_totals AS (
  SELECT Order_ID, SUM(Sales) AS order_total
  FROM ecommerce_sales
  GROUP BY Order_ID
),
avg_order AS (
  SELECT AVG(order_total) AS avg_aov FROM order_totals
)
SELECT ot.Order_ID, ot.order_total
FROM order_totals ot
CROSS JOIN avg_order ao
WHERE ot.order_total > ao.avg_aov
ORDER BY ot.order_total DESC;

SELECT
  Category,
  SUM(Sales) AS revenue,
  ROUND(SUM(Sales) / (SELECT SUM(Sales) FROM ecommerce_sales) * 100, 2) AS pct_of_total
FROM ecommerce_sales
GROUP BY Category
ORDER BY revenue DESC;

WITH monthly AS (
  SELECT
    DATE_FORMAT(Order_Date, '%Y-%m') AS year_month,
    SUM(Sales) AS revenue
  FROM ecommerce_sales
  WHERE Order_Date IS NOT NULL
  GROUP BY year_month
)
SELECT
  year_month,
  revenue,
  revenue - LAG(revenue) OVER (ORDER BY year_month) AS mom_change,
  ROUND((revenue - LAG(revenue) OVER (ORDER BY year_month)) / NULLIF(LAG(revenue) OVER (ORDER BY year_month),0) * 100, 2) AS mom_pct_change
FROM monthly
ORDER BY year_month;

WITH prod_rev AS (
  SELECT Category, Product, SUM(Sales) AS revenue
  FROM ecommerce_sales
  GROUP BY Category, Product
),
ranked AS (
  SELECT
    Category,
    Product,
    revenue,
    ROW_NUMBER() OVER (PARTITION BY Category ORDER BY revenue DESC) AS rn
  FROM prod_rev
)
SELECT * FROM ranked WHERE rn <= 5 ORDER BY Category, rn;

