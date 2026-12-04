# Olist E-Commerce Database Schema

Brazilian e-commerce marketplace, orders from 2016 to 2018.
All monetary values (price, freight_value, payment_value) are in Brazilian reais (BRL).
## Tables

### orders
One row per order. Central table.
- order_id: unique order ID
- customer_id: links to customers
- order_status: delivered, shipped, canceled, unavailable, invoiced, processing, created, approved
- order_purchase_timestamp: when the customer placed the order
- order_delivered_customer_date: when the customer received it
- order_estimated_delivery_date: delivery date promised to the customer

### order_items
One row per item in an order (an order can have several items).
- order_id: links to orders
- product_id: links to products
- seller_id: links to sellers
- price: item price (without shipping)
- freight_value: shipping cost of the item

### customers
- customer_id: ID used in orders (a new one is created for every order)
- customer_unique_id: the real customer (use this to count customers)
- customer_city, customer_state

### payments
One order can have several payment rows (e.g. card + voucher).
- order_id: links to orders
- payment_type: credit_card, boleto, voucher, debit_card
- payment_installments: number of installments
- payment_value: amount paid (includes shipping)

### reviews
- order_id: links to orders
- review_score: 1 to 5

### products
- product_id
- product_category_name: category in Portuguese (translate with category_translation)

### category_translation
- product_category_name: Portuguese name
- product_category_name_english: English name
- Two categories in products have no English translation: pc_gamer and portateis_cozinha_e_preparadores_de_alimentos.
- Always use LEFT JOIN with this table, and COALESCE(t.product_category_name_english, p.product_category_name) as the category name, so these products are not dropped.

### sellers
- seller_id, seller_city, seller_state

### geolocation
Zip code prefixes with latitude and longitude. Several rows per zip code.

## How tables connect
- orders.customer_id = customers.customer_id
- order_items.order_id = orders.order_id
- order_items.product_id = products.product_id
- order_items.seller_id = sellers.seller_id
- payments.order_id = orders.order_id
- reviews.order_id = orders.order_id
- products.product_category_name = category_translation.product_category_name