-- Insert customer records
INSERT INTO dim_customer
(customer_id, customer_name, city)
VALUES
('C001', 'Arun', 'Salem'),
('C002', 'Kumar', 'Chennai');


-- Insert product records
INSERT INTO dim_product
(product_name, category, brand)
VALUES
('Laptop', 'Electronics', 'Dell'),
('Mouse', 'Accessories', 'Logitech'),
('Keyboard', 'Accessories', 'HP');