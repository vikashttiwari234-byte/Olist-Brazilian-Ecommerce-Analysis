# Data Investigation Notes
## Olist Brazilian E-Commerce Public Dataset

## 1. Purpose
The data investigation phase examined the nine source datasets before cleaning and analysis. The objective was to understand table structure, row counts, missing values, duplicate records, key uniqueness, relationships, and potential data-quality issues.

## 2. Dataset Inventory

| Dataset | Raw rows | Columns | Investigation notes |
|---|---:|---:|---|
| Customers | 99,441 | 5 | No missing values or exact duplicate rows. `customer_id` is unique; `customer_unique_id` represents customer identity across orders. |
| Orders | 99,441 | 8 | `order_id` is unique. Several lifecycle timestamps are missing depending on order status. |
| Order Items | 112,650 | 7 | Multiple item rows can belong to one order. Maximum 21 items in an order. |
| Order Payments | 103,886 | 5 | Multiple payment records can belong to one order. Nine zero-value payment rows were investigated. |
| Order Reviews | 99,224 | 7 | Review comment fields contain many nulls. `review_id` and `order_id` are not unique across all rows. |
| Products | 32,951 | 9 | Product category and product dimension attributes contain missing values. |
| Sellers | 3,095 | 4 | Seller identifiers are unique; ZIP prefixes require consistent text formatting. |
| Geolocation | 1,000,163 | 5 | Many repeated ZIP/coordinate records; exact duplicate rows were removed during cleaning. |
| Category Translation | 71 | 2 | Translation lookup table for Portuguese product category names. |

## 3. Customer Investigation
- Customer records: 99,441.
- Unique `customer_id`: 99,441.
- Unique `customer_unique_id`: 96,096.
- Missing values: 0.
- Exact duplicate rows: 0.
- States represented: 27.
- São Paulo (`SP`) had the highest number of customer records (41,746).

`customer_id` identifies the customer record used by an order. `customer_unique_id` is the identity key used to identify repeat customers across separate customer records.

## 4. Orders Investigation
- Orders: 99,441.
- Unique order IDs: 99,441.
- Delivered: 96,478 (97.02%).
- Canceled: 625.
- Shipped: 1,107.
- Unavailable: 609.
- Invoiced: 314.
- Processing: 301.
- Created: 5.
- Approved: 2.
- Eight delivered orders had a missing actual customer-delivery timestamp.

Missing timestamps are not automatically treated as errors: different order statuses naturally have different lifecycle fields populated.

## 5. Order Items Investigation
- Item records: 112,650.
- Unique orders represented: 98,666.
- Exact duplicate rows: 0.
- Missing values: 0.
- Maximum items in one order: 21.
- Single-item orders: 88,863 (90.06%).
- Average item price: approximately R$120.65; median: R$74.99.
- Average freight value: approximately R$19.99; median: R$16.26.
- Price/freight correlation: approximately 0.414.

The item table is at order-item grain, not order grain. Order-level metrics must aggregate item rows before joining to one-row-per-order tables.

## 6. Order Payments Investigation
- Payment records: 103,886.
- Exact duplicate rows: 0.
- Missing values: 0.
- Credit card was the most common payment type (approximately 73.92% of payment records).
- Boleto represented approximately 19.04%.
- Nine records had a zero payment value across eight orders.
- Payment-to-order unmatched records: 0.

A zero-value payment row does not necessarily mean that an entire order had no payment. Some affected orders contained other positive payment rows.

## 7. Order Reviews Investigation
- Review records: 99,224.
- Review score 5 represented approximately 57.78% of records.
- Review title was missing in 87,656 records (88.34%).
- Review message was missing in 58,247 records (58.70%).
- Exact duplicate full rows: 0.
- Repeated `review_id` values: 814 extra occurrences; repeated IDs can be associated with multiple order IDs.
- Repeated `order_id` values: 551 extra occurrences.

Review analysis therefore distinguishes review records from unique orders. Where an order-level score is required, the script aggregates review scores by `order_id` before joining to order-level delivery data.

## 8. Products Investigation
- Products: 32,951.
- Missing product category: 610 (approximately 1.85%).
- Two products had missing weight/dimension attributes.
- Translation lookup rows: 71.
- Some original category labels do not have English translations; the EDA uses the original category name as a fallback.
- Products with no category are excluded from category-specific analyses, and this exclusion is documented.

## 9. Sellers Investigation
- Sellers: 3,095.
- States represented: 23.
- Cities represented: 611.
- Seven seller ZIP prefixes did not match the geolocation ZIP lookup.

## 10. Geolocation Investigation
- Original rows: 1,000,163.
- Rows after exact duplicate removal: 738,332.
- Exact duplicate rows removed: 261,831.
- A small number of coordinates fell outside approximate Brazil boundary checks; these were investigated and documented rather than silently deleted.
- ZIP prefixes are not guaranteed to map to a single coordinate or city. Geolocation should not be treated as a one-to-one dimension without an explicit aggregation rule.

## 11. Relationship Checks
The main joins used by the project are:
- Customers → Orders using `customer_id`.
- Orders → Order Items using `order_id`.
- Orders → Order Payments using `order_id`.
- Orders → Order Reviews using `order_id`.
- Order Items → Products using `product_id`.
- Order Items → Sellers using `seller_id`.
- Products → Category Translation using `product_category_name`.

The item, payment, and review tables can contain multiple rows per order. Aggregation or distinct order/category/seller pairs are required before combining these tables for order-level comparisons.

## 12. Investigation Conclusion
The source data is suitable for analysis after controlled cleaning and careful handling of table grain. The most important modeling risks are one-to-many joins, missing lifecycle timestamps, repeated review identifiers, missing category attributes, and ZIP-code geolocation ambiguity.
