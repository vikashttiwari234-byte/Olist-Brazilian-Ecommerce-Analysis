-- Olist business analysis queries
-- MySQL 8.0+
USE olist_analytics;

-- Q01. Monthly order trend
SELECT
    DATE_FORMAT(order_purchase_timestamp, '%Y-%m') AS order_month,
    COUNT(DISTINCT order_id) AS total_orders
FROM orders
WHERE order_purchase_timestamp IS NOT NULL
GROUP BY DATE_FORMAT(order_purchase_timestamp, '%Y-%m')
ORDER BY order_month;

-- Q02. Order status distribution and percentage
SELECT
    order_status,
    COUNT(*) AS total_orders,
    ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 2) AS order_percentage
FROM orders
GROUP BY order_status
ORDER BY total_orders DESC;

-- Q03. Monthly total recorded payment value (not profit)
SELECT
    DATE_FORMAT(o.order_purchase_timestamp, '%Y-%m') AS order_month,
    ROUND(SUM(p.payment_value), 2) AS total_payment_value
FROM orders o
JOIN order_payments p ON p.order_id = o.order_id
WHERE o.order_purchase_timestamp IS NOT NULL
GROUP BY DATE_FORMAT(o.order_purchase_timestamp, '%Y-%m')
ORDER BY order_month;

-- Q04. Top 10 product categories by item sales value
SELECT
    COALESCE(ct.product_category_name_english, pr.product_category_name) AS category_name,
    ROUND(SUM(oi.price), 2) AS item_sales_value,
    COUNT(*) AS order_item_rows
FROM order_items oi
JOIN products pr ON pr.product_id = oi.product_id
LEFT JOIN category_translation ct
    ON ct.product_category_name = pr.product_category_name
WHERE pr.product_category_name IS NOT NULL
GROUP BY COALESCE(ct.product_category_name_english, pr.product_category_name)
ORDER BY item_sales_value DESC
LIMIT 10;

-- Q05. One-time vs repeat customers
WITH customer_order_counts AS (
    SELECT
        c.customer_unique_id,
        COUNT(DISTINCT o.order_id) AS order_count
    FROM customers c
    JOIN orders o ON o.customer_id = c.customer_id
    GROUP BY c.customer_unique_id
)
SELECT
    CASE WHEN order_count = 1 THEN 'One-time' ELSE 'Repeat' END AS customer_type,
    COUNT(*) AS customers,
    ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 2) AS customer_percentage
FROM customer_order_counts
GROUP BY CASE WHEN order_count = 1 THEN 'One-time' ELSE 'Repeat' END;

-- Q06. Customer spending distribution (payment totals by unique customer)
WITH customer_spending AS (
    SELECT
        c.customer_unique_id,
        SUM(p.payment_value) AS total_spending,
        COUNT(DISTINCT o.order_id) AS orders_with_payment
    FROM customers c
    JOIN orders o ON o.customer_id = c.customer_id
    JOIN order_payments p ON p.order_id = o.order_id
    GROUP BY c.customer_unique_id
)
SELECT
    COUNT(*) AS customers_with_payment,
    ROUND(AVG(total_spending), 2) AS average_spending,
    ROUND(MIN(total_spending), 2) AS minimum_spending,
    ROUND(MAX(total_spending), 2) AS maximum_spending,
    ROUND(AVG(orders_with_payment), 2) AS average_paid_orders
FROM customer_spending;

-- Q07. Customer count by state
SELECT
    customer_state,
    COUNT(DISTINCT customer_unique_id) AS unique_customers
FROM customers
GROUP BY customer_state
ORDER BY unique_customers DESC;

-- Q08. Total recorded payment value by customer state
SELECT
    c.customer_state,
    ROUND(SUM(p.payment_value), 2) AS total_payment_value
FROM customers c
JOIN orders o ON o.customer_id = c.customer_id
JOIN order_payments p ON p.order_id = o.order_id
GROUP BY c.customer_state
ORDER BY total_payment_value DESC;

-- Q09. Average payment per unique customer by state
WITH customer_state_spending AS (
    SELECT
        c.customer_state,
        c.customer_unique_id,
        SUM(p.payment_value) AS customer_payment_total
    FROM customers c
    JOIN orders o ON o.customer_id = c.customer_id
    JOIN order_payments p ON p.order_id = o.order_id
    GROUP BY c.customer_state, c.customer_unique_id
)
SELECT
    customer_state,
    COUNT(*) AS customers_with_payment,
    ROUND(AVG(customer_payment_total), 2) AS average_payment_per_customer
FROM customer_state_spending
GROUP BY customer_state
ORDER BY average_payment_per_customer DESC;

-- Q10. Overall delivery performance
WITH delivered_orders AS (
    SELECT
        order_id,
        order_purchase_timestamp,
        order_delivered_customer_date,
        order_estimated_delivery_date,
        CASE
            WHEN order_delivered_customer_date <= order_estimated_delivery_date THEN 'On Time'
            WHEN order_delivered_customer_date > order_estimated_delivery_date THEN 'Late'
        END AS delivery_status,
        TIMESTAMPDIFF(
            SECOND, order_purchase_timestamp, order_delivered_customer_date
        ) / 86400.0 AS delivery_days
    FROM orders
    WHERE order_status = 'delivered'
      AND order_purchase_timestamp IS NOT NULL
      AND order_delivered_customer_date IS NOT NULL
      AND order_estimated_delivery_date IS NOT NULL
)
SELECT
    delivery_status,
    COUNT(*) AS total_orders,
    ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 2) AS percentage,
    ROUND(AVG(delivery_days), 2) AS average_delivery_days
FROM delivered_orders
GROUP BY delivery_status;

-- Q11. State-wise late delivery percentage
WITH state_delivery AS (
    SELECT
        c.customer_state,
        o.order_id,
        CASE
            WHEN o.order_delivered_customer_date > o.order_estimated_delivery_date THEN 1
            ELSE 0
        END AS is_late
    FROM orders o
    JOIN customers c ON c.customer_id = o.customer_id
    WHERE o.order_status = 'delivered'
      AND o.order_delivered_customer_date IS NOT NULL
      AND o.order_estimated_delivery_date IS NOT NULL
)
SELECT
    customer_state,
    COUNT(DISTINCT order_id) AS delivered_orders,
    SUM(is_late) AS late_orders,
    ROUND(100.0 * SUM(is_late) / COUNT(DISTINCT order_id), 2) AS late_delivery_percentage
FROM state_delivery
GROUP BY customer_state
ORDER BY late_delivery_percentage DESC;

-- Q12. Review score by delivery performance (average review score per order first)
WITH order_review_score AS (
    SELECT order_id, AVG(review_score) AS average_review_score
    FROM order_reviews
    WHERE review_score IS NOT NULL
    GROUP BY order_id
),
delivery_review AS (
    SELECT
        o.order_id,
        CASE
            WHEN o.order_delivered_customer_date <= o.order_estimated_delivery_date THEN 'On Time'
            WHEN o.order_delivered_customer_date > o.order_estimated_delivery_date THEN 'Late'
        END AS delivery_status,
        r.average_review_score
    FROM orders o
    JOIN order_review_score r ON r.order_id = o.order_id
    WHERE o.order_status = 'delivered'
      AND o.order_delivered_customer_date IS NOT NULL
      AND o.order_estimated_delivery_date IS NOT NULL
)
SELECT
    delivery_status,
    COUNT(*) AS orders_with_review,
    ROUND(AVG(average_review_score), 2) AS average_review_score
FROM delivery_review
GROUP BY delivery_status;

-- Q13. Seller item sales and sales contribution
WITH seller_sales AS (
    SELECT seller_id, SUM(price) AS item_sales
    FROM order_items
    GROUP BY seller_id
)
SELECT
    seller_id,
    ROUND(item_sales, 2) AS item_sales,
    ROUND(100.0 * item_sales / SUM(item_sales) OVER (), 2) AS sales_contribution_percentage,
    RANK() OVER (ORDER BY item_sales DESC) AS seller_rank
FROM seller_sales
ORDER BY item_sales DESC
LIMIT 20;

-- Q14. Seller sales concentration (cumulative contribution)
WITH seller_sales AS (
    SELECT seller_id, SUM(price) AS item_sales
    FROM order_items
    GROUP BY seller_id
),
ranked_sellers AS (
    SELECT
        seller_id,
        ROW_NUMBER() OVER (ORDER BY item_sales DESC) AS seller_rank,
        SUM(item_sales) OVER (
            ORDER BY item_sales DESC
            ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
        ) / SUM(item_sales) OVER () AS cumulative_sales_share
    FROM seller_sales
)
SELECT
    MIN(seller_rank) AS sellers_required_to_reach_80_percent
FROM ranked_sellers
WHERE cumulative_sales_share >= 0.80;

-- Q15. Seller satisfaction (order-level review score linked to distinct seller-order pairs)
WITH order_review_score AS (
    SELECT order_id, AVG(review_score) AS average_review_score
    FROM order_reviews
    WHERE review_score IS NOT NULL
    GROUP BY order_id
),
seller_orders AS (
    SELECT DISTINCT seller_id, order_id
    FROM order_items
)
SELECT
    so.seller_id,
    COUNT(*) AS reviewed_orders,
    ROUND(AVG(r.average_review_score), 2) AS average_review_score
FROM seller_orders so
JOIN order_review_score r ON r.order_id = so.order_id
GROUP BY so.seller_id
HAVING COUNT(*) >= 100
ORDER BY average_review_score DESC;

-- Q16. Order basket size vs item value and freight
WITH order_basket AS (
    SELECT
        order_id,
        COUNT(*) AS item_count,
        SUM(price) AS item_value,
        SUM(freight_value) AS freight_value
    FROM order_items
    GROUP BY order_id
)
SELECT
    CASE
        WHEN item_count = 1 THEN '1 item'
        WHEN item_count = 2 THEN '2 items'
        WHEN item_count BETWEEN 3 AND 5 THEN '3-5 items'
        ELSE '6+ items'
    END AS basket_size,
    COUNT(*) AS orders,
    ROUND(AVG(item_value), 2) AS average_item_value,
    ROUND(AVG(freight_value), 2) AS average_freight,
    ROUND(100.0 * SUM(freight_value) / NULLIF(SUM(item_value), 0), 2) AS freight_to_item_value_pct
FROM order_basket
GROUP BY basket_size
ORDER BY MIN(item_count);

-- Q17. Payment type vs payment value (aggregate order/payment-type first)
WITH order_payment_type AS (
    SELECT order_id, payment_type, SUM(payment_value) AS payment_value
    FROM order_payments
    GROUP BY order_id, payment_type
)
SELECT
    payment_type,
    COUNT(DISTINCT order_id) AS orders,
    ROUND(AVG(payment_value), 2) AS average_payment_value,
    ROUND(SUM(payment_value), 2) AS total_payment_value
FROM order_payment_type
GROUP BY payment_type
ORDER BY average_payment_value DESC;

-- Median payment value by payment type (MySQL 8 window-function approach)
WITH order_payment_type AS (
    SELECT order_id, payment_type, SUM(payment_value) AS payment_value
    FROM order_payments
    GROUP BY order_id, payment_type
),
ranked_values AS (
    SELECT
        payment_type,
        payment_value,
        ROW_NUMBER() OVER (PARTITION BY payment_type ORDER BY payment_value) AS rn,
        COUNT(*) OVER (PARTITION BY payment_type) AS cnt
    FROM order_payment_type
)
SELECT
    payment_type,
    ROUND(AVG(payment_value), 2) AS median_payment_value
FROM ranked_values
WHERE rn IN (FLOOR((cnt + 1) / 2), FLOOR((cnt + 2) / 2))
GROUP BY payment_type
ORDER BY payment_type;

-- Q18. Payment installments vs payment value (only orders with one payment row)
WITH payment_counts AS (
    SELECT order_id, COUNT(*) AS payment_rows
    FROM order_payments
    GROUP BY order_id
),
single_payment_orders AS (
    SELECT p.order_id, p.payment_installments, p.payment_value
    FROM order_payments p
    JOIN payment_counts pc ON pc.order_id = p.order_id
    WHERE pc.payment_rows = 1
      AND p.payment_installments > 0
)
SELECT
    CASE
        WHEN payment_installments = 1 THEN '1'
        WHEN payment_installments = 2 THEN '2'
        WHEN payment_installments BETWEEN 3 AND 4 THEN '3-4'
        WHEN payment_installments BETWEEN 5 AND 6 THEN '5-6'
        WHEN payment_installments BETWEEN 7 AND 10 THEN '7-10'
        ELSE '11+'
    END AS installment_group,
    COUNT(*) AS orders,
    ROUND(AVG(payment_value), 2) AS average_payment_value
FROM single_payment_orders
GROUP BY installment_group
ORDER BY MIN(payment_installments);

-- Q19. Product weight vs freight cost
SELECT
    CASE
        WHEN pr.product_weight_g <= 500 THEN 'Under 500g'
        WHEN pr.product_weight_g <= 1000 THEN '500g-1kg'
        WHEN pr.product_weight_g <= 5000 THEN '1-5kg'
        WHEN pr.product_weight_g <= 10000 THEN '5-10kg'
        ELSE '10kg+'
    END AS weight_group,
    COUNT(*) AS order_item_rows,
    ROUND(AVG(oi.freight_value), 2) AS average_freight
FROM order_items oi
JOIN products pr ON pr.product_id = oi.product_id
WHERE pr.product_weight_g > 0
GROUP BY weight_group
ORDER BY MIN(pr.product_weight_g);

-- Q20. State-wise order cancellation
SELECT
    c.customer_state,
    COUNT(DISTINCT o.order_id) AS total_orders,
    COUNT(DISTINCT CASE WHEN o.order_status = 'canceled' THEN o.order_id END) AS canceled_orders,
    ROUND(
        100.0 * COUNT(DISTINCT CASE WHEN o.order_status = 'canceled' THEN o.order_id END)
        / COUNT(DISTINCT o.order_id), 2
    ) AS cancellation_percentage
FROM orders o
JOIN customers c ON c.customer_id = o.customer_id
GROUP BY c.customer_state
ORDER BY cancellation_percentage DESC;

-- Q21A. Day-wise order trend
SELECT
    DAYNAME(order_purchase_timestamp) AS purchase_day,
    COUNT(DISTINCT order_id) AS total_orders
FROM orders
WHERE order_purchase_timestamp IS NOT NULL
GROUP BY DAYOFWEEK(order_purchase_timestamp), DAYNAME(order_purchase_timestamp)
ORDER BY DAYOFWEEK(order_purchase_timestamp);

-- Q21B. Hour-wise order trend
SELECT
    HOUR(order_purchase_timestamp) AS purchase_hour,
    COUNT(DISTINCT order_id) AS total_orders
FROM orders
WHERE order_purchase_timestamp IS NOT NULL
GROUP BY HOUR(order_purchase_timestamp)
ORDER BY purchase_hour;

-- Q22. Approval-to-carrier handover time (not seller-only processing time)
SELECT
    COUNT(*) AS valid_orders,
    ROUND(AVG(TIMESTAMPDIFF(SECOND, order_approved_at, order_delivered_carrier_date) / 3600.0), 2)
        AS average_processing_hours,
    ROUND(MIN(TIMESTAMPDIFF(SECOND, order_approved_at, order_delivered_carrier_date) / 3600.0), 2)
        AS minimum_processing_hours,
    ROUND(MAX(TIMESTAMPDIFF(SECOND, order_approved_at, order_delivered_carrier_date) / 3600.0), 2)
        AS maximum_processing_hours
FROM orders
WHERE order_approved_at IS NOT NULL
  AND order_delivered_carrier_date IS NOT NULL
  AND order_delivered_carrier_date >= order_approved_at;

-- Q23. Review submission delay after delivery; negative values are counted separately
SELECT
    COUNT(*) AS review_records_with_both_timestamps,
    SUM(CASE WHEN TIMESTAMPDIFF(SECOND, o.order_delivered_customer_date,
                                r.review_answer_timestamp) < 0 THEN 1 ELSE 0 END)
        AS negative_delay_records,
    ROUND(AVG(
        CASE WHEN r.review_answer_timestamp >= o.order_delivered_customer_date
             THEN TIMESTAMPDIFF(SECOND, o.order_delivered_customer_date,
                                r.review_answer_timestamp) / 86400.0
        END
    ), 2) AS average_nonnegative_delay_days,
    ROUND(MAX(
        CASE WHEN r.review_answer_timestamp >= o.order_delivered_customer_date
             THEN TIMESTAMPDIFF(SECOND, o.order_delivered_customer_date,
                                r.review_answer_timestamp) / 86400.0
        END
    ), 2) AS maximum_nonnegative_delay_days
FROM order_reviews r
JOIN orders o ON o.order_id = r.order_id
WHERE r.review_answer_timestamp IS NOT NULL
  AND o.order_delivered_customer_date IS NOT NULL;


-- Q24. Category-wise customer satisfaction
WITH order_review_score AS (
    SELECT order_id, AVG(review_score) AS average_review_score
    FROM order_reviews
    WHERE review_score IS NOT NULL
    GROUP BY order_id
),
order_category AS (
    SELECT DISTINCT
        oi.order_id,
        COALESCE(ct.product_category_name_english, p.product_category_name) AS category_name
    FROM order_items oi
    JOIN products p ON p.product_id = oi.product_id
    LEFT JOIN category_translation ct
        ON ct.product_category_name = p.product_category_name
    WHERE p.product_category_name IS NOT NULL
)
SELECT
    oc.category_name,
    COUNT(DISTINCT oc.order_id) AS orders_with_review,
    ROUND(AVG(r.average_review_score), 2) AS average_review_score
FROM order_category oc
JOIN order_review_score r ON r.order_id = oc.order_id
GROUP BY oc.category_name
ORDER BY average_review_score DESC;

-- Q25. Seller delivery performance
WITH seller_order AS (
    SELECT DISTINCT seller_id, order_id
    FROM order_items
),
seller_delivery AS (
    SELECT
        so.seller_id,
        so.order_id,
        CASE
            WHEN o.order_delivered_customer_date > o.order_estimated_delivery_date THEN 1
            ELSE 0
        END AS is_late,
        TIMESTAMPDIFF(
            SECOND, o.order_purchase_timestamp, o.order_delivered_customer_date
        ) / 86400.0 AS delivery_days
    FROM seller_order so
    JOIN orders o ON o.order_id = so.order_id
    WHERE o.order_status = 'delivered'
      AND o.order_purchase_timestamp IS NOT NULL
      AND o.order_delivered_customer_date IS NOT NULL
      AND o.order_estimated_delivery_date IS NOT NULL
)
SELECT
    seller_id,
    COUNT(*) AS delivered_orders,
    SUM(is_late) AS late_orders,
    ROUND(100.0 * SUM(is_late) / COUNT(*), 2) AS late_delivery_percentage,
    ROUND(AVG(delivery_days), 2) AS average_delivery_days
FROM seller_delivery
GROUP BY seller_id
HAVING COUNT(*) >= 100
ORDER BY late_delivery_percentage DESC;

-- Q26. Payment type vs customer satisfaction
WITH order_review_score AS (
    SELECT order_id, AVG(review_score) AS average_review_score
    FROM order_reviews
    WHERE review_score IS NOT NULL
    GROUP BY order_id
),
order_payment_types AS (
    SELECT DISTINCT order_id, payment_type
    FROM order_payments
)
SELECT
    pt.payment_type,
    COUNT(DISTINCT pt.order_id) AS orders_with_review,
    ROUND(AVG(r.average_review_score), 2) AS average_review_score
FROM order_payment_types pt
JOIN order_review_score r ON r.order_id = pt.order_id
GROUP BY pt.payment_type
ORDER BY average_review_score DESC;

-- Q27. Product category vs delivery performance
WITH order_category AS (
    SELECT DISTINCT
        oi.order_id,
        COALESCE(ct.product_category_name_english, p.product_category_name) AS category_name
    FROM order_items oi
    JOIN products p ON p.product_id = oi.product_id
    LEFT JOIN category_translation ct
        ON ct.product_category_name = p.product_category_name
    WHERE p.product_category_name IS NOT NULL
),
category_delivery AS (
    SELECT
        oc.category_name,
        oc.order_id,
        o.order_delivered_customer_date,
        o.order_estimated_delivery_date,
        TIMESTAMPDIFF(
            SECOND, o.order_purchase_timestamp, o.order_delivered_customer_date
        ) / 86400.0 AS delivery_days
    FROM order_category oc
    JOIN orders o ON o.order_id = oc.order_id
    WHERE o.order_status = 'delivered'
      AND o.order_purchase_timestamp IS NOT NULL
      AND o.order_delivered_customer_date IS NOT NULL
      AND o.order_estimated_delivery_date IS NOT NULL
)
SELECT
    category_name,
    COUNT(DISTINCT order_id) AS delivered_orders,
    ROUND(AVG(delivery_days), 2) AS average_delivery_days,
    SUM(CASE WHEN order_delivered_customer_date > order_estimated_delivery_date THEN 1 ELSE 0 END)
        AS late_orders,
    ROUND(
        100.0 * SUM(CASE WHEN order_delivered_customer_date > order_estimated_delivery_date THEN 1 ELSE 0 END)
        / COUNT(DISTINCT order_id), 2
    ) AS late_delivery_percentage
FROM category_delivery
GROUP BY category_name
ORDER BY late_delivery_percentage DESC;

-- Q28. Monthly customer review trend
SELECT
    DATE_FORMAT(review_creation_date, '%Y-%m') AS review_month,
    COUNT(*) AS review_records,
    ROUND(AVG(review_score), 2) AS average_review_score
FROM order_reviews
WHERE review_creation_date IS NOT NULL
  AND review_score IS NOT NULL
GROUP BY DATE_FORMAT(review_creation_date, '%Y-%m')
ORDER BY review_month;
