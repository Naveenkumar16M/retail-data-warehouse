-- 1. View complete order details
SELECT
    f.order_id,
    c.customer_name,
    p.product_name,
    f.quantity,
    f.unit_price,
    f.line_amount
FROM fact_orders f
JOIN dim_customer c
    ON f.customer_id = c.customer_id
JOIN dim_product p
    ON f.product_id = p.product_id;


-- 2. Calculate total sales per customer
SELECT
    c.customer_name,
    SUM(f.line_amount) AS total_sales
FROM fact_orders f
JOIN dim_customer c
    ON f.customer_id = c.customer_id
GROUP BY c.customer_name;


-- 3. Calculate total warehouse sales
SELECT SUM(line_amount) AS total_sales
FROM fact_orders;