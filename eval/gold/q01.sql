SELECT COUNT(*) AS total_orders
FROM orders
WHERE EXTRACT(YEAR FROM order_purchase_timestamp) = 2018
