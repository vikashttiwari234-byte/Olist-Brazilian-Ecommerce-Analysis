# Power BI Dashboard Build Guide
## Olist Brazilian E-Commerce Analytics

> This folder contains the model design, DAX measures, and report specification. A native `.pbix` report must be created and saved in Power BI Desktop; this package does not pretend that a PBIX has already been generated or tested.

## 1. Load the data
In Power BI Desktop, select **Get Data → Text/CSV** and load the nine cleaned files from `data/row/cleaned/`. Use these model table names:

- `Customers`
- `Orders`
- `OrderItems`
- `OrderPayments`
- `OrderReviews`
- `Products`
- `Sellers`
- `Geolocation`
- `CategoryTranslation`

Set ZIP prefixes and all IDs to Text. Set order/review timestamps to Date/Time. Set payment, price, and freight fields to Decimal Number or Fixed Decimal Number.

## 2. Recommended relationships
Use single-direction filtering from the one-side dimension/order tables to the many-side tables:

| One side | Many side | Relationship |
|---|---|---|
| Customers[customer_id] | Orders[customer_id] | 1:* |
| Orders[order_id] | OrderItems[order_id] | 1:* |
| Orders[order_id] | OrderPayments[order_id] | 1:* |
| Orders[order_id] | OrderReviews[order_id] | 1:* |
| Products[product_id] | OrderItems[product_id] | 1:* |
| Sellers[seller_id] | OrderItems[seller_id] | 1:* |
| CategoryTranslation[product_category_name] | Products[product_category_name] | 1:* |

Do not create a direct relationship from Geolocation to Customers or Sellers using ZIP prefix: the geolocation table contains multiple records per ZIP prefix. A one-to-many relationship would be ambiguous unless you first create a documented one-row-per-ZIP lookup.

Avoid bidirectional relationships unless a specific visual requires them and the effect has been tested. Do not join the payment and item fact tables directly; both connect through Orders.

## 3. Date table
Create the `OrderPurchaseDate` and `OrderDeliveryDate` date-only calculated columns in Orders using the expressions at the top of `DAX_Measures.dax`. Then create a dedicated calendar table and mark it as the Date table:

```DAX
Date =
CALENDAR (
    MIN ( Orders[OrderPurchaseDate] ),
    MAX ( Orders[OrderPurchaseDate] )
)
```

Add columns:

```DAX
Year = YEAR ( 'Date'[Date] )
Month Number = MONTH ( 'Date'[Date] )
Month = FORMAT ( 'Date'[Date], "MMM" )
Year Month = FORMAT ( 'Date'[Date], "YYYY-MM" )
```

Create an active relationship from `Date[Date]` to `Orders[OrderPurchaseDate]`. If you want date slicers for purchase and delivery dates, create a separate role-playing delivery date table or use an inactive relationship with `USERELATIONSHIP`.

## 4. DAX measures
Use `DAX_Measures.dax` as the starter measure library. Create measures in Power BI Desktop and validate each one against the Python report. In particular:
- Total Payment Value comes from OrderPayments.
- Total Item Sales and Total Freight come from OrderItems.
- Do not add payment value and item sales together as if they were the same metric.
- Review score is a review-record measure unless you aggregate to one score per order.
- Late Delivery Rate uses only delivered orders with both actual and estimated delivery dates.

## 5. Suggested report pages

### Page 1 – Executive Overview
KPI cards:
- Total Orders
- Delivered Order Rate
- Total Payment Value
- Total Item Sales
- Average Review Score
- Late Delivery Rate

Visuals:
- Monthly Order Trend (line chart)
- Monthly Total Payment Value (line chart)
- Order Status Distribution (bar/donut)
- Top 10 Product Categories by Item Sales (bar chart)
- State-wise Payment Value (bar chart or map using customer state)

Slicers: purchase year/month, customer state, order status.

### Page 2 – Customers & Products
Visuals:
- One-time vs Repeat Customers
- Customer Spending Distribution
- Top Product Categories by Sales
- Category-wise Average Review Score
- Payment Type vs Average Payment Value
- Basket Size vs Average Item Value/Freight

Slicers: customer state, category, payment type.

### Page 3 – Delivery & Sellers
Visuals:
- On-time vs Late Delivery
- State-wise Late Delivery Percentage
- Average Delivery Days by Month
- Seller Item Sales Ranking
- Seller Sales Concentration
- Seller-associated Review Score

Slicers: state, seller, delivery status, date.

## 6. Validation checklist
Before calling the dashboard complete:
1. Compare total order count with Python (99,441).
2. Compare delivered count with Python (96,478).
3. Compare total recorded payment value with Python (R$16,008,872.12).
4. Compare item sales value with Python (R$13,591,643.70).
5. Confirm the dashboard does not inflate totals because of one-to-many relationships.
6. Save the finished report as `PowerBI/Olist_Ecommerce_Analytics.pbix`.
7. Export screenshots of each report page to `PowerBI/Screenshots/`.

## 7. Interpretation cautions
- Payment value is not revenue recognized or profit.
- Item sales value is not profit.
- Review scores are customer review records; order-level comparisons should aggregate multiple review rows by order.
- A category review score is an order-associated score, not a verified product rating.
- Seller-associated review scores do not prove seller causation.
