-- Insert order item records
-- line_amount is generated automatically by PostgreSQL

INSERT INTO fact_orders
(order_id, customer_id, product_id, quantity, unit_price)
VALUES
(101, 'C001', 1, 2, 40000),
(101, 'C001', 2, 1, 800),
(102, 'C002', 3, 1, 1500);