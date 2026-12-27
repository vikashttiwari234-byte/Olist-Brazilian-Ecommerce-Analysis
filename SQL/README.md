# MySQL Phase – Setup and Execution Guide

## Requirements
- MySQL Server 8.0 or later.
- MySQL Workbench (recommended).
- The nine cleaned CSV files in `data/row/cleaned/`.

## 1. Create the database and tables
1. Open MySQL Workbench and connect to your local MySQL server.
2. Open and execute `01_create_schema.sql`.
3. Confirm that the `olist_analytics` schema and nine tables were created.

## 2. Import the cleaned CSV files
Use **Table Data Import Wizard** in MySQL Workbench. Import the cleaned files in this order:

1. `olist_customers_dataset.csv` → `customers`
2. `olist_sellers_dataset.csv` → `sellers`
3. `olist_products_dataset.csv` → `products`
4. `product_category_name_translation.csv` → `category_translation`
5. `olist_geolocation_dataset.csv` → `geolocation`
6. `olist_orders_dataset.csv` → `orders`
7. `olist_order_items_dataset.csv` → `order_items`
8. `olist_order_payments_dataset.csv` → `order_payments`
9. `olist_order_reviews_dataset.csv` → `order_reviews`

For `geolocation`, do not map the CSV columns to the generated `geolocation_row_id` column. For `order_reviews`, do not map the CSV columns to the generated `review_row_id` column. MySQL generates these surrogate keys.

If the Workbench wizard reports a foreign-key import error, confirm that parent tables were imported first and that the correct schema is selected. Do not disable constraints to hide data-integrity problems.

## 3. Run business queries
Open and execute `02_business_analysis_queries.sql`. Run `03_data_validation.sql` after import to check row counts and orphan keys. It contains monthly trends, order status, payment, category sales, customer behaviour, state analysis, delivery, review, seller, basket, installment, freight, and operational queries.

## 4. Validate imported row counts
Run:

```sql
USE olist_analytics;

SELECT 'customers' AS table_name, COUNT(*) AS row_count FROM customers
UNION ALL SELECT 'orders', COUNT(*) FROM orders
UNION ALL SELECT 'order_items', COUNT(*) FROM order_items
UNION ALL SELECT 'order_payments', COUNT(*) FROM order_payments
UNION ALL SELECT 'order_reviews', COUNT(*) FROM order_reviews
UNION ALL SELECT 'products', COUNT(*) FROM products
UNION ALL SELECT 'sellers', COUNT(*) FROM sellers
UNION ALL SELECT 'geolocation', COUNT(*) FROM geolocation
UNION ALL SELECT 'category_translation', COUNT(*) FROM category_translation;
```

Expected cleaned row counts:
- customers 99,441
- orders 99,441
- order_items 112,650
- order_payments 103,886
- order_reviews 99,224
- products 32,951
- sellers 3,095
- geolocation 738,332
- category_translation 71

## Interpretation notes
- `payment_value` is recorded customer payment value, not profit.
- `order_items.price` is item sales value, not profit.
- Multiple payment rows can belong to one order.
- Multiple item rows can belong to one order.
- Multiple review records can belong to one order; order-level review comparisons aggregate review scores by order first.
- Review IDs are repeated in the source, so the schema uses a generated `review_row_id` as the primary key.
- Delivery analysis requires valid actual and estimated delivery timestamps.
- Seller and category review metrics are associations with orders, not direct causal seller/product ratings.
