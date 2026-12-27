# Data Dictionary and Table Grain

| Table | Grain (one row represents) | Primary/unique key | Main relationships |
|---|---|---|---|
| Customers | One customer record | `customer_id` | `customer_id` → Orders |
| Orders | One order | `order_id` | `customer_id` → Customers |
| OrderItems | One item within an order | (`order_id`, `order_item_id`) | `order_id` → Orders; `product_id` → Products; `seller_id` → Sellers |
| OrderPayments | One payment sequence within an order | (`order_id`, `payment_sequential`) | `order_id` → Orders |
| OrderReviews | One review record | No single unique source key; repeated IDs are retained | `order_id` → Orders |
| Products | One product | `product_id` | `product_id` → OrderItems; category → CategoryTranslation |
| Sellers | One seller | `seller_id` | `seller_id` → OrderItems |
| Geolocation | One ZIP/coordinate/city/state record | No single unique source key; exact duplicate rows removed during cleaning | ZIP prefix is a lookup attribute, not a unique relationship |
| CategoryTranslation | One Portuguese-to-English category mapping | `product_category_name` | Category name → Products |

## Important fields

### Customers
- `customer_id`: customer record identifier used by Orders.
- `customer_unique_id`: identity key used for repeat-customer analysis.
- `customer_zip_code_prefix`: five-character ZIP prefix; keep as text.
- `customer_state`: Brazilian state abbreviation.

### Orders
- `order_id`: unique order identifier.
- `order_status`: current order status in the source data.
- `order_purchase_timestamp`: purchase timestamp.
- `order_approved_at`: payment approval timestamp.
- `order_delivered_carrier_date`: carrier handover timestamp.
- `order_delivered_customer_date`: actual customer delivery timestamp.
- `order_estimated_delivery_date`: estimated delivery date.

### OrderItems
- `order_item_id`: item sequence within an order.
- `price`: item price; sum is item sales value, not profit.
- `freight_value`: freight charged for the item.

### OrderPayments
- `payment_sequential`: payment sequence within an order.
- `payment_type`: payment method.
- `payment_installments`: number of installments.
- `payment_value`: recorded payment amount.

### OrderReviews
- `review_id`: source review identifier; repeated values exist in the source.
- `review_score`: score from 1 to 5.
- `review_creation_date`: review creation date.
- `review_answer_timestamp`: review response/submission timestamp used in the delay analysis.

### Products
- `product_category_name`: Portuguese category key.
- `product_weight_g`: product weight in grams.
- `product_length_cm`, `product_height_cm`, `product_width_cm`: product dimensions in centimetres.

### Sellers
- `seller_id`: unique seller identifier.
- `seller_zip_code_prefix`: five-character ZIP prefix; keep as text.
- `seller_city`, `seller_state`: seller location attributes.

### CategoryTranslation
- `product_category_name`: Portuguese category key used by Products.
- `product_category_name_english`: English display label.

### Geolocation
- `geolocation_zip_code_prefix`: five-character ZIP prefix.
- `geolocation_lat`, `geolocation_lng`: coordinate values.
- Multiple rows can exist for one ZIP prefix; do not assume ZIP is unique.

## Join-grain warning
OrderItems, OrderPayments, and OrderReviews can each contain multiple rows per order. Joining these raw tables together can multiply rows and inflate sums. Aggregate each table to the required grain or use distinct order-level bridge sets before combining measures.
