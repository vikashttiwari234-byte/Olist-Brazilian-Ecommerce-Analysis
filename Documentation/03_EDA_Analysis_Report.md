# Exploratory Data Analysis (EDA) Report
## Olist Brazilian E-Commerce Data Analysis

## 1. Executive Summary

This report presents an exploratory analysis of the Olist Brazilian E-Commerce dataset to understand order trends, payment patterns, product category performance, customer purchasing behaviour, customer satisfaction, seller performance, delivery efficiency, and operational patterns.

The analysis produced the following key findings:

- Approximately **97.02% of all orders** reached delivered status.
- November 2017 recorded the highest monthly order volume, with **7,544 orders**.
- Health & Beauty generated the highest product item sales value, at **R$ 1,258,681.34**.
- Approximately **96.88% of customers** placed only one order, while 3.12% were repeat customers.
- High-spending customers represented approximately **7.97%** of the analysed customer base but contributed **34.35%** of total customer spending.
- São Paulo recorded the highest customer count and total recorded payment value among Brazilian states.
- Among delivered orders with complete required dates, **91.89% were delivered on time**, while 8.11% were late.
- Late-delivery orders had a lower average review score (2.57) than on-time orders (4.29).
- A relatively small group of sellers contributed a substantial share of marketplace item sales. Approximately 17.58% of sellers contributed 80% of total item sales.
- Larger and heavier products were generally associated with higher freight costs.
- Monday recorded the highest order volume, while Saturday recorded the lowest.
- 4 PM was the peak ordering hour, with 6,675 orders.
- The average review submission delay was 3.59 days, while the median was 2.02 days.

These findings provide insights into customer retention, sales concentration, geographic performance, customer satisfaction, delivery operations, and payment behaviour.

## 2. Analysis Scope and Business Questions

The EDA phase focused on answering the following business questions:

1. How does monthly order volume change over time?
2. What is the distribution of order statuses?
3. How does total recorded payment value vary across months?
4. Which product categories generate the highest item sales value?
5. What proportion of customers are one-time versus repeat customers?
6. How is customer spending distributed?
7. How do high-spending customers differ from regular-spending customers?
8. Which Brazilian states have the highest customer concentration?
9. Which states contribute the highest total payment value?
10. How does average payment per customer vary across states?
11. What proportion of delivered orders arrive on time?
12. Which states experience higher delivery delays?
13. How are delivery performance and customer satisfaction associated?
14. How do customer review scores change over time?
15. How does customer satisfaction vary across product categories?
16. How concentrated are marketplace sales among sellers?
17. How does customer satisfaction vary across sellers?
18. How does delivery performance vary across sellers?
19. How are basket size, order value, and freight cost related?
20. How do payment installments relate to order payment value?
21. How does product weight relate to freight cost?
22. How do product dimensions relate to freight cost?
23. How do payment values vary across payment methods?
24. Do customer review scores vary across payment methods?
25. Do delivery times and late-delivery percentages vary across product categories?
26. How do order cancellation rates vary across states?
27. Which days of the week receive the highest order volumes?
28. Which hours of the day receive the highest order volumes?
29. How long does it take for an order to move from approval to carrier handover?
30. How long do customers take to submit reviews after delivery?

---

## 3. Monthly Order Trend Analysis

**Business Question:** How does monthly order volume change over time?

### Methodology

- Used `order_purchase_timestamp` to identify the purchase month.
- Grouped orders by month.
- Counted unique `order_id` values for each month.
- Visualized the monthly trend using a line chart.

### Key Findings

- Highest monthly order volume: November 2017.
- Total orders in November 2017: **7,544**.
- Lowest recorded monthly volume: September 2016, with 4 orders.
- Order volume increased considerably during 2017.
- Monthly order activity remained relatively high during much of 2018.

The very low order counts in the final observed months should be interpreted carefully because the dataset has an observation-period limitation.

### Business Insight

The business experienced substantial growth in order activity during 2017. November 2017 was the strongest month by order volume.

The reduced activity in the final observed months should not automatically be interpreted as a business decline without checking the dataset's collection period.

**Visualization:** Monthly Order Trend (Line Chart)

## 4. Order Status Analysis

**Business Question:** What is the distribution of order statuses?

### Methodology

- Grouped orders by `order_status`.
- Counted unique order IDs for each status.
- Calculated each status as a percentage of total unique orders.
- Used a bar chart to compare order statuses.

### Key Findings

| Order Status | Total Orders | Percentage |
|---|---:|---:|
| Delivered | 96,478 | 97.02% |
| Shipped | 1,107 | 1.11% |
| Canceled | 625 | 0.63% |
| Unavailable | 609 | 0.61% |
| Invoiced | 314 | 0.32% |
| Processing | 301 | 0.30% |
| Created | 5 | 0.01% |
| Approved | 2 | 0.00% |

Percentages are rounded to two decimal places.

### Business Insight

Approximately 97% of orders reached delivered status, indicating a high proportion of successfully completed deliveries in the dataset.

Cancelled and unavailable orders together represented approximately 1.24% of all orders.

The remaining non-delivered statuses should be considered separately because they may represent orders at different stages of the fulfilment process.

**Visualization:** Order Status Distribution (Bar Chart)

## 5. Monthly Total Payment Value Analysis

**Business Question:** How does total recorded payment value change over time?

### Methodology

- Merged the Orders and Order Payments datasets using `order_id`.
- Extracted the purchase month from `order_purchase_timestamp`.
- Grouped payment records by month.
- Calculated the sum of `payment_value`.
- Visualized the monthly trend using a line chart.

Multiple payment records belonging to the same order were retained during aggregation.

### Key Findings

| Month | Total Payment Value |
|---|---:|
| November 2017 | R$ 1,194,882.80 |
| April 2018 | R$ 1,160,785.48 |
| January 2018 | R$ 1,115,004.18 |

November 2017 recorded the highest monthly total payment value.

Monthly payment values remained relatively strong during much of 2018, while the final observed months contained substantially lower recorded values.

### Business Insight

The monthly payment trend broadly reflects the increase in order activity during the major growth period.

November 2017 was the strongest month in both order volume and total recorded payment value.

**Important Metric Definition:** This analysis measures the sum of recorded `payment_value`. It should not be interpreted as net revenue or profit because payment values may include freight and other order-level payment components.

**Visualization:** Monthly Total Payment Value Trend (Line Chart)

## 6. Product Category Sales Analysis

**Business Question:** Which product categories generate the highest item sales value?

### Methodology

- Merged Order Items with Products using `product_id`.
- Merged the result with the category translation dataset.
- Used English category names wherever translations were available.
- Used original Portuguese category names as a fallback where English translations were unavailable.
- Excluded records with both original and translated category names missing.
- Aggregated item `price` by product category.
- Ranked categories by total item sales value.

### Top 10 Product Categories

| Rank | Product Category | Total Sales Value |
|---:|---|---:|
| 1 | Health & Beauty | R$ 1,258,681.34 |
| 2 | Watches & Gifts | R$ 1,205,005.68 |
| 3 | Bed, Bath & Table | R$ 1,036,988.68 |
| 4 | Sports & Leisure | R$ 988,048.97 |
| 5 | Computers & Accessories | R$ 911,954.32 |
| 6 | Furniture & Decor | R$ 729,762.49 |
| 7 | Cool Stuff | R$ 635,290.85 |
| 8 | Housewares | R$ 632,248.66 |
| 9 | Auto | R$ 592,720.11 |
| 10 | Garden Tools | R$ 485,256.46 |

**Lowest category by item sales value:** Security & Services — R$ 283.29.

### Data Consideration

A total of 1,603 order-item records had both original and English category names missing. These records were excluded from category-level aggregation.

### Business Insight

Health & Beauty and Watches & Gifts were the two highest-performing product categories by total item price.

These categories may deserve further investigation when evaluating product assortment, category-level marketing, and sales opportunities.

**Metric Definition:** Category sales represent the sum of order-item `price`. Freight charges are not included, and this metric does not represent profit.

**Visualization:** Top 10 Product Categories by Sales (Horizontal Bar Chart)

## 7. Customer Purchase Behaviour Analysis

**Business Question:** How frequently do customers place orders?

### Methodology

- Merged Orders with Customers using `customer_id`.
- Used `customer_unique_id` to identify individual customers across orders.
- Counted unique order IDs for each customer.
- Classified customers into one-time and repeat customer groups.
- Calculated the percentage of each group.

### Key Findings

| Customer Type | Total Customers | Percentage |
|---|---:|---:|
| One-time Customers | 93,099 | 96.88% |
| Repeat Customers | 2,997 | 3.12% |
| Total | 96,096 | 100% |

### Purchase Frequency Distribution

| Number of Orders | Customers |
|---:|---:|
| 1 | 93,099 |
| 2 | 2,745 |
| 3 | 203 |
| 4 | 30 |
| 5 | 8 |
| 6 | 6 |
| 7 | 3 |
| 9 | 1 |
| 17 | 1 |

A total of 49 customers placed four or more orders.

### Business Insight

The analysis shows that most customers placed only one order.

The repeat customer proportion of 3.12% indicates a potential opportunity to investigate customer retention and repeat-purchase behaviour.

Further investigation could examine whether repeat purchasing differs by product category, purchase timing, or customer location.

**Visualization:** Customer Purchase Frequency Distribution (Bar Chart)

## 8. Customer Spending Analysis

**Business Question:** How much do customers spend, and how is spending distributed?

### Methodology

- Aggregated multiple payment records at the order level using `order_id`.
- Merged order-level payment values with customer order information.
- Grouped spending by `customer_unique_id`.
- Calculated descriptive statistics.
- Created a histogram and boxplot to understand spending distribution.
- Used the Interquartile Range (IQR) method to identify potential high-spending outliers.

One order without a corresponding payment record was excluded by the inner join. One customer was consequently absent from the spending analysis.

### Customer Spending Statistics

| Metric | Value |
|---|---:|
| Customers in Spending Analysis | 96,095 |
| Average Spending | R$ 166.59 |
| Median Spending | R$ 108.00 |
| Standard Deviation | R$ 231.43 |
| Minimum Spending | R$ 0.00 |
| First Quartile (Q1) | R$ 63.12 |
| Third Quartile (Q3) | R$ 183.53 |
| Maximum Spending | R$ 13,664.08 |

Two customers had zero total recorded spending.

### Spending Distribution

The mean spending value was higher than the median, indicating a right-skewed spending distribution.

A relatively small number of customers had substantially higher spending than the majority.

### IQR-Based Outlier Analysis

The Interquartile Range method was used:

- Q1 = R$ 63.12
- Q3 = R$ 183.53
- IQR = R$ 120.41
- Lower Bound = -R$ 117.50
- Upper Bound = R$ 364.14

Customers spending above R$ 364.14 were classified as potential high-spending outliers.

**Potential high-spending customers:** 7,656 (approximately 7.97%).

These customers were retained in the analysis. Statistical outliers do not automatically represent incorrect records.

### Business Insight

Customer spending was concentrated around relatively lower values, while a smaller group of customers accounted for substantially higher spending.

This suggests that customer value varies considerably across the customer base.

**Visualizations:**
- Customer Spending Distribution (Histogram)
- Customer Spending Boxplot

## 9. Customer Segment Comparison

**Business Question:** How do high-spending customers differ from regular-spending customers?

### Methodology

Customers were segmented using the IQR upper bound:

- High-Spending Customer: Total spending greater than R$ 364.14.
- Regular-Spending Customer: Total spending less than or equal to R$ 364.14.

For each segment, the analysis calculated:

- Total customers
- Average spending
- Median spending
- Average orders
- Weighted average payment value per paid order

The average payment value per paid order is calculated by dividing the total spending of each customer segment by the total number of paid orders in that segment. This represents a weighted segment-level average, not the average of individual customers' payment averages.

### Segment Comparison

| Metric | High-Spending Customers | Regular-Spending Customers |
|---|---:|---:|
| Total Customers | 7,656 | 88,439 |
| Average Spending | R$ 718.37 | R$ 118.83 |
| Median Spending | R$ 553.94 | R$ 99.75 |
| Average Orders | 1.13 | 1.03 |
| Weighted Average Payment per Paid Order | R$ 638.47 | R$ 115.71 |

### Spending Contribution

| Customer Segment | Total Spending | Contribution |
|---|---:|---:|
| High-Spending Customers | R$ 5,499,815.74 | 34.35% |
| Regular-Spending Customers | R$ 10,509,056.38 | 65.65% |
| Total | R$ 16,008,872.12 | 100% |

### Business Insight

High-spending customers represented only 7.97% of the analysed customer base but contributed 34.35% of total customer spending.

Their average customer-level payment value per paid order was considerably higher than that of regular-spending customers.

The difference in average order frequency was relatively small (1.13 compared with 1.03). This suggests that higher payment value per paid order is an important characteristic of the high-spending segment.

**Interpretation Note:** The segments were defined using total spending, so higher spending within the high-spending group is expected by construction. The comparison is descriptive, not evidence that customer segmentation itself causes higher spending.

**Visualization:** Customer Segment Contribution to Total Spending (Horizontal Bar Chart)

## 10. Customer Geographic Analysis

**Business Question:** Which Brazilian states have the highest customer concentration?

### Methodology

- Grouped customer records by `customer_state`.
- Counted unique `customer_unique_id` values.
- Sorted states by customer count.
- Visualized the top 10 states using a horizontal bar chart.

### Top 10 States by Unique Customers

| Rank | State | Unique Customers |
|---:|---|---:|
| 1 | SP | 40,302 |
| 2 | RJ | 12,384 |
| 3 | MG | 11,259 |
| 4 | RS | 5,277 |
| 5 | PR | 4,882 |
| 6 | SC | 3,534 |
| 7 | BA | 3,277 |
| 8 | DF | 2,075 |
| 9 | ES | 1,964 |
| 10 | GO | 1,952 |

### Key Findings

- São Paulo had the highest number of unique customers.
- Rio de Janeiro and Minas Gerais ranked second and third.
- The top three states accounted for approximately 66.54% of all unique customers.

### Business Insight

Customer distribution was geographically concentrated, with São Paulo representing the largest customer market.

The top three states together accounted for approximately two-thirds of the customer base, suggesting that these markets are important when evaluating regional business performance.

**Visualization:** Top 10 States by Customer Count (Horizontal Bar Chart)

## 11. State-wise Total Payment Value Analysis

**Business Question:** Which Brazilian states contribute the highest total payment value?

### Methodology

- Combined customer order information with customer state information.
- Aggregated payment records at the order level.
- Joined the order-level payment summary with customer state information.
- Grouped total payment value by state.
- Ranked states by total payment value.

### Top 10 States by Total Payment Value

| Rank | State | Total Payment Value |
|---:|---|---:|
| 1 | SP | R$ 5,998,226.96 |
| 2 | RJ | R$ 2,144,379.69 |
| 3 | MG | R$ 1,872,257.26 |
| 4 | RS | R$ 890,898.54 |
| 5 | PR | R$ 811,156.38 |
| 6 | SC | R$ 623,086.43 |
| 7 | BA | R$ 616,645.82 |
| 8 | DF | R$ 355,141.08 |
| 9 | GO | R$ 350,092.31 |
| 10 | ES | R$ 325,967.55 |

### Key Findings

- São Paulo recorded the highest total payment value.
- Rio de Janeiro and Minas Gerais were the next two largest contributors.
- The top three states together contributed approximately 62.56% of total recorded payment value.
- The analysis covered R$ 16,008,872.12 in recorded customer spending.

One order without a payment record was excluded from this state-level payment analysis.

### Business Insight

São Paulo led both customer concentration and total payment value.

However, customer share and payment-value share were not identical. This suggests that geographic performance should be evaluated using multiple measures rather than customer count alone.

**Metric Definition:** This represents total recorded payment value, not profit or net revenue.

**Visualization:** Top 10 States by Total Payment Value (Horizontal Bar Chart)

## 12. Average Payment per Customer by State

### Business Objective

To identify how average recorded payment value per unique customer varies across Brazilian states.

### Key Findings

- Paraíba (PB) recorded the highest average payment per customer at R$272.73.
- São Paulo (SP) recorded the lowest average at R$148.83, despite having the highest total payment value.
- Acre (AC), Rondônia (RO), and Amapá (AP) also ranked among the top five states.
- Smaller states showed relatively high averages, but their customer bases were considerably smaller.

### Business Insights

- Higher total payment value does not necessarily indicate higher average payment per customer.
- São Paulo generates the highest overall payment value because of its much larger customer base.
- State-level averages help identify differences in customer payment contribution across regions.

### Methodology

Average Payment per Customer = Total Recorded Payment Value / Total Unique Customers

The calculation uses state-wise total payment value divided by all unique customers in each state.

### Visualization

A horizontal bar chart was created to compare the top 10 states by average payment per customer.

### Analysis Limitation

One order without a payment record was excluded from the payment aggregation. Therefore, the metric represents recorded payment value divided by all unique customers, not average spending among customers with payment records. Results from states with smaller customer bases should be interpreted cautiously.

## 13. Delivery Performance Analysis

### Business Objective

To evaluate delivery efficiency by measuring actual delivery time and comparing actual delivery dates against estimated delivery dates.

### Key Findings

- Total Delivered Orders: 96,478
- Orders Included in Analysis: 96,470
- Orders Excluded Due to Missing Required Dates: 8
- Average Delivery Time: 12.56 days
- Median Delivery Time: 10.22 days
- On-Time Deliveries: 88,644 (91.89%)
- Late Deliveries: 7,826 (8.11%)

### Business Insights

- Approximately 91.89% of analysed orders were delivered on or before their estimated delivery dates.
- Around 8.11% of orders experienced delivery delays.
- The average delivery time was higher than the median, suggesting that some relatively long delivery times increased the overall average.
- Reducing late deliveries could improve operational efficiency and customer experience.

### Methodology

Actual Delivery Time = Actual Delivery Date − Purchase Date

Delivery Delay = Actual Delivery Date − Estimated Delivery Date

Orders delivered after the estimated date were classified as Late. Orders delivered on or before the estimated date were classified as On Time.

### Analysis Limitations

- Eight delivered orders were excluded because at least one required date was missing.
- The analysis covers delivered orders only; canceled and other non-delivered orders were excluded.
- Overall results do not identify which states, sellers, or product categories contribute most to delivery delays.

## 14. State-wise Delivery Performance Analysis

### Business Objective

To identify regional differences in delivery performance and determine which Brazilian states experience higher delivery delays.

### Key Findings

- Alagoas (AL) recorded the highest late delivery percentage at 23.93%.
- Maranhão (MA) ranked second with 19.67%.
- Piauí (PI) recorded 15.97% late deliveries.
- São Paulo (SP), despite having the highest delivered order volume (40,494), recorded a relatively low late delivery rate of 5.89%.
- Rondônia (RO) recorded the lowest late delivery percentage at 2.88%.

### Business Insights

- Delivery performance varies considerably across Brazilian states.
- AL and MA represent potential areas for logistics investigation because of their relatively high late delivery percentages.
- SP demonstrates relatively strong delivery performance despite handling the largest order volume.
- States with smaller order volumes should be interpreted cautiously because a small number of delayed orders can significantly affect their percentages.

### Methodology

Delivered orders were joined with customer location data using `customer_id`.

State-wise metrics were calculated:

- Total Delivered Orders
- Average Delivery Time
- Late Delivered Orders
- Late Delivery Percentage

Late Delivery Percentage = (Late Delivered Orders / Total Delivered Orders) × 100

### Visualization

A horizontal bar chart was created to compare the top 10 states with the highest late delivery percentages.

### Analysis Limitation

The analysis includes 96,470 delivered orders with all required date fields available. Regional differences may reflect distance, logistics infrastructure, seller location, and other operational factors; this analysis alone does not establish their causes.

## 15. Review Score vs Delivery Performance Analysis

### Business Objective

To evaluate the relationship between delivery performance and customer satisfaction by comparing review scores for on-time and late delivered orders.

### Key Findings

- Total delivered orders with matching review records: 95,824.
- Late delivery orders: 7,661.
- On-time delivery orders: 88,163.
- Average review score for late deliveries: 2.57.
- Average review score for on-time deliveries: 4.29.
- Median review score for late deliveries: 2.0.
- Median review score for on-time deliveries: 5.0.

### Customer Satisfaction Comparison

| Satisfaction Level | Late Delivery | On-time Delivery |
|---|---:|---:|
| Low Satisfaction | 53.99% | 9.19% |
| Medium Satisfaction | 11.45% | 8.04% |
| High Satisfaction | 34.56% | 82.77% |

### Key Business Insights

1. Late delivery orders have a substantially lower average review score (2.57) compared with on-time orders (4.29).
2. Approximately 53.99% of late delivery orders fall into the low satisfaction category.
3. Approximately 82.77% of on-time delivery orders fall into the high satisfaction category.
4. The findings indicate a strong association between delivery performance and customer satisfaction.
5. Improving delivery reliability may provide an opportunity to improve customer experience and satisfaction.

### Methodology

- Aggregated multiple review records at the order level using average review scores.
- Joined order-level review summaries with delivered order data using `order_id`.
- Compared average and median review scores across delivery status groups.
- Classified satisfaction into three categories:
  - Low Satisfaction: Average score ≤ 2
  - Medium Satisfaction: Average score > 2 and < 4
  - High Satisfaction: Average score ≥ 4
- Calculated the percentage distribution of satisfaction categories within each delivery status.

### Visualization

A 100% stacked bar chart was created to compare the proportion of low, medium, and high customer satisfaction across on-time and late deliveries.

### Analysis Limitations

- Only delivered orders with complete delivery dates and matching review records were included.
- Multiple reviews for the same order were represented using their average score.
- Fractional average review scores can occur when an order has multiple reviews.
- The analysis identifies an association, not proof that late delivery directly causes lower review scores.
- Other factors influencing customer satisfaction were not independently evaluated.

## 16. Monthly Customer Review Trend Analysis

### Business Objective

To analyze monthly customer review scores and identify changes in customer satisfaction over the observation period.

### Key Findings

- Total review records analyzed: 99,224.
- Total months analyzed: 23.
- Lowest monthly average review score: 2.36 in December 2016 (45 reviews).
- Highest monthly average review score: 4.34 in January 2017 (239 reviews).
- March 2018 recorded an average review score of 3.73.
- The average review score improved to 4.29 in July 2018.
- August 2018 recorded the highest review volume, with 8,987 reviews and an average score of 4.21.

### Key Business Insights

1. Monthly average review scores generally remained around 4.0 or above during most of the analyzed period.
2. A noticeable decline occurred in December 2017 and March 2018.
3. Review scores improved after March 2018, reaching 4.29 in July 2018.
4. August 2018 had the highest review volume among the analyzed months.
5. Months with very few reviews, particularly December 2016 and January 2017, should be interpreted cautiously because their average scores are based on relatively small samples.

### Methodology

- Converted `review_creation_date` into datetime format.
- Extracted monthly periods using the review creation date.
- Grouped review records by month.
- Calculated total review records and average review score for each month.
- Visualized monthly average review scores using a line chart.

### Visualization

A line chart was created to display monthly average customer review scores across the observation period.

### Analysis Limitations

- The analysis uses review creation month rather than order purchase month.
- Monthly averages are based on available review records.
- Review volume varies across months, which can affect the stability of monthly averages.
- The analysis identifies trends but does not establish the causes of changes in customer satisfaction.
- The available review period ends in August 2018.

## 17. Product Category-wise Customer Satisfaction Analysis

### Business Objective

To evaluate how customer satisfaction varies across different product categories based on average review scores.

### Methodology

- Combined order items with product category information.
- Used English category translations wherever available, with original category names as fallback.
- Removed duplicate order-category combinations to ensure each order contributes only once per category.
- Connected category data with order-level average review scores.
- Calculated total orders, average review score, and median review score for each category.
- Created a horizontal bar chart using categories with at least 100 orders to improve comparison reliability.

### Key Findings

- Books General Interest recorded an average review score of 4.46 across 508 orders.
- Luggage Accessories achieved an average score of 4.33 across 1,030 orders.
- Health and Beauty recorded 4.18 across 8,771 orders.
- Bed Bath Table recorded 3.97 across 9,313 orders.
- Office Furniture recorded 3.62 across 1,263 orders, indicating comparatively lower customer satisfaction among categories with substantial order volume.
- Most categories had a median review score of 5.0, although average scores varied.

### Business Insights

- Customer satisfaction differs across product categories.
- Office Furniture and some fashion-related categories may require further investigation into product quality, seller performance, product descriptions, and delivery experience.
- Categories with very few orders should not be considered reliable indicators of overall customer satisfaction.

### Business Recommendations

- Investigate lower-rated categories to identify recurring customer complaints.
- Review seller and product-level performance in categories with comparatively lower satisfaction.
- Monitor customer feedback regularly to identify changes in category-level satisfaction.

### Analytical Limitation

The analysis associates an order-level review score with every distinct category purchased in that order. Therefore, these scores represent category-associated order satisfaction, not direct product-specific ratings. The findings indicate associations and do not establish the causes of customer dissatisfaction.

## 18. Seller Performance and Sales Concentration Analysis

### Business Objective

To identify top-performing marketplace sellers and understand how total item sales are distributed across the seller base.

### Methodology

- Grouped order item records by seller ID.
- Calculated unique orders, total items sold, total item sales, and average item price.
- Combined seller performance data with seller location information.
- Calculated each seller's percentage contribution to total marketplace item sales.
- Ranked sellers by total sales and calculated cumulative sales contribution.
- Created a Pareto chart to visualize seller sales concentration.

### Key Findings

- Total sellers analyzed: 3,095.
- Total item sales: R$13,591,643.70.
- Top seller generated R$229,472.63 in item sales, contributing 1.69% of total sales.
- Top 10 sellers contributed 13.15% of total sales.
- Top 50 sellers contributed 32.89%.
- Top 100 sellers contributed 45.06%.
- 544 sellers, representing approximately 17.58% of the seller base, contributed 80% of total item sales.

### Business Insights

- Marketplace sales are concentrated among a relatively small group of sellers.
- No individual seller contributes more than 1.69% of total item sales.
- High-performing sellers play an important role in marketplace sales generation.
- The remaining seller base represents an opportunity for seller development and growth.

### Business Recommendations

- Monitor sales and operational performance of high-contributing sellers.
- Identify successful practices that can help lower-performing sellers improve.
- Avoid excessive dependency on a small group of sellers.
- Track seller contribution and concentration regularly.

### Analytical Limitation

The analysis uses the sum of item prices and does not represent profit or net revenue. Seller sales contribution alone does not measure seller profitability, customer satisfaction, or operational quality.

## 19. Seller-wise Customer Satisfaction Analysis

### Business Objective

To identify sellers associated with higher and lower customer satisfaction based on order review scores.

### Methodology

- Connected order items with seller information.
- Removed duplicate seller-order combinations.
- Joined seller orders with order-level average review scores.
- Calculated total reviewed orders, average review score, and median review score for each seller.
- Included seller location details for further comparison.
- Focused on sellers with at least 100 reviewed orders to reduce the influence of very small samples.
- Created separate horizontal bar charts for the top 10 and bottom 10 sellers.

### Key Findings

- 3,090 sellers had reviewed orders.
- 209 sellers had at least 100 reviewed orders.
- The highest average seller-associated review score was 4.60 across 101 orders.
- The lowest average score was 2.33 across 114 orders.
- Seller `7c67e144...` had 976 reviewed orders and an average score of 3.49, making it an important candidate for further investigation.

### Business Insights

- Customer satisfaction varies considerably across sellers.
- High order volume does not necessarily indicate higher customer satisfaction.
- Sellers with consistently lower review scores may require further performance investigation.

### Business Recommendations

- Investigate recurring complaints associated with lower-scoring sellers.
- Examine product quality, packaging, seller communication, and delivery experience.
- Identify practices followed by higher-satisfaction sellers that could be adopted by others.
- Monitor seller-associated review scores over time.

### Analytical Limitation

Review scores are associated with orders, not directly assigned to individual sellers. If an order contains products from multiple sellers, the same order-level review score is associated with each seller. Therefore, these results should not be interpreted as direct seller ratings or proof of seller-specific performance.

## 20. Seller-wise Delivery Performance Analysis

### Business Objective

To compare delivery performance across sellers and identify sellers associated with higher and lower late-delivery percentages.

### Methodology

- Connected order items with seller IDs.
- Removed duplicate seller-order combinations.
- Joined seller orders with the completed delivery dataset.
- Calculated total delivered orders, average delivery time, and late-delivered orders for each seller.
- Calculated late-delivery percentage for every seller.
- Added seller city and state information.
- Focused on sellers with at least 100 delivered orders for more meaningful comparison.
- Created separate horizontal bar charts for the 10 sellers with the highest and lowest late-delivery percentages.

### Key Findings

- Total sellers with delivered orders: 2,970.
- Sellers with at least 100 delivered orders: 210.
- Highest late-delivery percentage: 23.14%, with 90 late deliveries out of 389 orders.
- Second-highest late-delivery percentage: 22.22%, with 24 late deliveries out of 108 orders.
- Lowest late-delivery percentage: 0%, with no late deliveries among 112 orders.
- Several sellers recorded late-delivery percentages below 2%.

### Business Insights

- Delivery performance varies considerably across sellers.
- Some sellers have relatively high late-delivery percentages despite having substantial order volumes.
- Sellers with consistently low late-delivery percentages may provide useful operational benchmarks.
- Seller location alone does not establish the cause of delivery delays.

### Business Recommendations

- Investigate sellers with higher late-delivery percentages.
- Examine shipping processes, dispatch practices, and logistics coordination.
- Identify operational practices followed by sellers with better delivery performance.
- Monitor late-delivery percentages regularly.

### Analytical Limitation

Delivery outcomes are associated with every seller in an order. If an order contains products from multiple sellers, the same delivery outcome is associated with each seller. Therefore, the analysis does not establish that a particular seller directly caused a delivery delay. Delivery performance can also depend on logistics providers and destination locations.

## 21. Order Basket Size vs Order Value & Freight Cost Analysis

### Business Objective

To understand the relationship between the number of items purchased in an order, total item value, and freight cost.

### Methodology

- Grouped order items by `order_id`.
- Calculated item count, total item price, and total freight cost for each order.
- Classified orders into four basket-size groups: 1 item, 2 items, 3–5 items, and 6+ items.
- Compared average and median order item value, average freight cost, and freight-to-item-value percentage.

### Key Findings

| Basket Size | Orders | Average Item Value | Median Item Value | Average Freight | Freight / Item Value |
|---|---:|---:|---:|---:|---:|
| 1 item | 88,863 | R$ 130.38 | R$ 79.99 | R$ 20.37 | 15.62% |
| 2 items | 7,516 | R$ 175.10 | R$ 119.80 | R$ 37.21 | 21.25% |
| 3–5 items | 2,031 | R$ 272.13 | R$ 177.00 | R$ 63.35 | 23.28% |
| 6+ items | 256 | R$ 535.72 | R$ 287.99 | R$ 131.29 | 24.51% |

### Business Insights

- The marketplace has a strong concentration of single-item purchases.
- Larger baskets are associated with higher order values and higher freight costs.
- Freight costs represent a larger proportion of item value for larger baskets, suggesting an opportunity to investigate shipping efficiency and product combinations.

### Business Recommendation

The business could investigate product bundling and shipping optimization opportunities while considering product weight, dimensions, and delivery destination.

### Limitation

This analysis identifies associations between basket size, item value, and freight cost. It does not establish causation. Item value represents the sum of product prices, excluding freight, and should not be interpreted as profit.

## 22. Payment Installments vs Order Payment Value Analysis

### Business Objective

To examine the relationship between payment installment counts and order payment values.

### Methodology

- Grouped payment records by order ID.
- Calculated total payment value and payment record count for each order.
- Selected orders with exactly one payment record to avoid ambiguity in installment counts.
- Excluded orders with zero or missing installment values.
- Classified orders into six installment groups.
- Compared average and median payment values across the groups.

### Key Findings

| Installment Group | Orders | Average Payment Value | Median Payment Value |
|---|---:|---:|---:|
| 1 | 46,264 | R$ 121.32 | R$ 79.33 |
| 2 | 12,099 | R$ 128.26 | R$ 111.03 |
| 3–4 | 17,197 | R$ 151.90 | R$ 114.52 |
| 5–6 | 8,971 | R$ 195.11 | R$ 133.85 |
| 7–10 | 11,617 | R$ 333.26 | R$ 205.84 |
| 11+ | 329 | R$ 358.72 | R$ 214.59 |

- One-installment payments represented the largest group, with 46,264 orders.
- Average payment value increased from R$121.32 for one installment to R$358.72 for 11+ installments.
- Median payment value increased from R$79.33 to R$214.59 across the same groups.
- The 11+ installment group contained only 329 orders and should be interpreted cautiously.

### Business Insights

- Higher installment groups are associated with higher order payment values.
- Installment flexibility may be relevant when examining customer payment behaviour.
- The relationship suggests that higher-value purchases are more frequently associated with larger installment counts.

### Business Recommendation

The marketplace could examine installment preferences alongside order value when evaluating payment options and customer purchasing patterns.

### Limitations

- Orders with multiple payment records were excluded.
- Two orders with zero installments were excluded.
- The analysis identifies an association, not causation.
- Payment value should not be interpreted as profit.

## 23. Product Weight vs Freight Cost Analysis

### Business Objective

To understand the relationship between product weight and freight cost at the order-item level.

### Methodology

- Merged order items with product information using `product_id`.
- Classified products into five weight categories.
- Excluded records with missing, zero, or negative product weights.
- Calculated average and median freight costs for each weight category.

### Key Findings

| Product Weight | Order Items | Average Freight Cost |
|---|---:|---:|
| Under 500g | 47,478 | R$ 15.23 |
| 500g–1kg | 20,494 | R$ 17.15 |
| 1–5kg | 30,760 | R$ 20.28 |
| 5–10kg | 8,596 | R$ 30.68 |
| 10kg+ | 5,296 | R$ 54.62 |

- Under 500g products had an average freight cost of R$15.23.
- Products weighing 10kg or more had an average freight cost of R$54.62.
- Median freight increased from R$15.10 for products under 500g to R$43.78 for products weighing 10kg or more.
- The under 500g category contained the highest number of order items, with 47,478 records.

### Business Insights

- Heavier products are associated with higher freight costs.
- Product weight is an important factor to consider when evaluating shipping expenses.
- Lightweight products account for the largest share of order-item records in this dataset.

### Business Recommendation

The marketplace could investigate weight-based shipping estimates and logistics optimization, particularly for heavier products.

### Data Quality and Limitations

- Total order items: 112,650.
- All order items successfully matched with product records.
- 18 records had missing product weights and 8 had zero or negative weights.
- A total of 112,624 valid records were included.
- Freight cost is also influenced by product dimensions, delivery distance, destination, and logistics conditions. This analysis identifies association, not causation.

## 24. Product Dimensions vs Freight Cost Analysis

### Business Objective

To understand the relationship between product dimensions and freight cost.

### Methodology

- Merged order items with product dimension data using `product_id`.
- Calculated product volume in cubic centimeters using length, height, and width.
- Classified products into five volume categories.
- Excluded records with missing or invalid dimensions.
- Compared average and median freight costs across volume categories.

### Key Findings

| Product Volume | Order Items | Average Freight Cost | Median Freight Cost |
|---|---:|---:|---:|
| Under 1,000 cm³ | 7,996 | R$ 14.62 | R$ 14.52 |
| 1,000–5,000 cm³ | 40,913 | R$ 15.94 | R$ 15.10 |
| 5,000–10,000 cm³ | 20,788 | R$ 18.53 | - |
| 10,000–50,000 cm³ | 35,504 | R$ 20.97 | - |
| 50,000+ cm³ | 7,431 | R$ 47.51 | R$ 36.69 |

- Products under 1,000 cm³ had an average freight cost of R$14.62.
- Products with a volume of 50,000 cm³ or more had an average freight cost of R$47.51.
- The largest volume category had approximately 3.25 times the average freight cost of the smallest category.
- The 1,000–5,000 cm³ category contained the highest number of order items, with 40,913 records.

### Business Insights

- Larger product volumes are associated with higher freight costs.
- Product dimensions should be considered alongside product weight when evaluating shipping expenses.
- The marketplace could investigate shipping cost optimization for larger products.

### Business Recommendation

The business could evaluate dimension-based shipping estimates and investigate whether packaging optimization can reduce freight expenses for bulky products.

### Data Quality and Limitations

- Total order items: 112,650.
- All order items successfully matched with product records.
- 18 records had missing dimensions.
- No zero or negative dimensions were found.
- A total of 112,632 valid records were included.
- Calculated product volume is not equivalent to actual volumetric shipping weight. Packaging, product weight, destination, and logistics policies may also influence freight cost.

## 25. Payment Type vs Order Payment Value Analysis

### Business Question

Do different payment methods show differences in average and median payment values?

### Business Purpose

To understand customer payment behaviour and identify differences in transaction values across payment methods.

### Key Findings

| Payment Type | Orders | Average Payment Value | Median Payment Value |
|---|---:|---:|---:|
| Credit Card | 76,505 | R$ 163.94 | R$ 107.08 |
| Boleto | 19,784 | R$ 145.03 | R$ 93.89 |
| Debit Card | 1,528 | R$ 142.66 | R$ 89.30 |
| Voucher | 3,866 | R$ 98.15 | R$ 64.81 |
| Not Defined | 3 | R$ 0.00 | - |

- Credit card recorded the highest average payment value of R$163.94 and median payment value of R$107.08, across 76,505 orders.
- Boleto recorded an average payment value of R$145.03 and median of R$93.89, across 19,784 orders.
- Debit card recorded an average payment value of R$142.66 and median of R$89.30, across 1,528 orders.
- Voucher recorded the lowest average payment value among the four major payment methods, at R$98.15, with a median of R$64.81.
- The `not_defined` category contained only 3 orders with zero payment value.

### Business Insights

Credit cards were the dominant payment method in terms of order volume and also recorded the highest average and median payment values.

Voucher transactions showed comparatively lower payment values. This indicates differences in transaction patterns across payment methods, although it does not establish that the payment method causes higher or lower spending.

Average payment values were higher than median values across the major payment methods, suggesting that higher-value transactions influence the averages.

### Business Recommendation

The business can monitor payment-method usage and transaction values to understand customer payment preferences. Payment-method-specific promotions can be evaluated using further customer and transaction analysis.

### Analysis Note

Payment amounts were aggregated at the order and payment-type level. Orders involving multiple payment methods contribute separately to each relevant payment type. The `not_defined` category has only three records and is excluded from meaningful comparisons. Payment value represents recorded customer payments, not profit.

## 26. Payment Type vs Customer Satisfaction Analysis

### Business Question

Do customer review scores vary across different payment methods?

### Business Purpose

To compare customer satisfaction patterns across payment methods and identify any noticeable differences in review scores.

### Key Findings

| Payment Type | Orders | Average Review Score |
|---|---:|---:|
| Debit Card | 1,521 | 4.17 |
| Credit Card | 75,910 | 4.09 |
| Boleto | 19,636 | 4.09 |
| Voucher | 3,829 | 4.02 |
| Not Defined | 3 | 1.67 |

- Debit card transactions recorded the highest average review score of 4.17 across 1,521 orders.
- Credit card transactions recorded an average review score of 4.09 across 75,910 orders.
- Boleto transactions also recorded an average review score of 4.09 across 19,636 orders.
- Voucher transactions recorded an average review score of 4.02 across 3,829 orders.
- The `not_defined` category had only 3 orders and an average score of 1.67.

### Business Insights

Customer satisfaction scores were relatively similar across the four major payment methods, with average scores ranging from 4.02 to 4.17.

All four major payment methods had a median review score of 5. Debit card had the highest average score, but its smaller sample size should be considered when interpreting the result.

The findings do not establish that payment method directly influences customer satisfaction.

### Analysis Note

Order-level average review scores were associated with each payment type used in the corresponding order. Orders involving multiple payment methods may appear in more than one payment-type group. Therefore, the groups are not completely independent. The `not_defined` category contains only three orders and should not be used for meaningful comparisons.

## 27. Product Category vs Delivery Performance Analysis

### Business Question

Do delivery times and late delivery percentages vary across product categories?

### Business Purpose

To identify product categories associated with relatively higher delivery delays and understand category-wise delivery performance.

### Key Findings

| Product Category | Late Delivery Percentage | Orders |
|---|---:|---:|
| Audio | 12.93% | 348 |
| Fashion Underwear & Beach | 12.82% | 117 |
| Books Technical | 10.94% | 256 |
| Home Confort | 10.46% | 392 |
| Office Furniture | 9.17% | 1,254 |

- Audio recorded a late delivery percentage of 12.93% across 348 orders.
- Fashion Underwear & Beach recorded 12.82% across 117 orders.
- Books Technical recorded 10.94% across 256 orders.
- Home Confort recorded 10.46% across 392 orders.
- Office Furniture had the highest average delivery time among the larger categories, at 20.64 days, with a late delivery percentage of 9.17%.

### Business Insights

Audio and Fashion Underwear & Beach showed relatively high late delivery percentages among categories with meaningful order volumes.

Office Furniture had a comparatively long average delivery time, indicating that delivery duration and delivery lateness should be monitored separately.

Categories with very small order volumes may show unusually high or low percentages. These results should be interpreted cautiously.

### Business Recommendation

The business can monitor delivery performance for Audio, Fashion Underwear & Beach, Books Technical and Office Furniture. Further investigation into seller locations, customer destinations and logistics partners may help identify factors associated with delivery delays.

### Analysis Note

Each order-category combination was counted once. Orders containing multiple product categories are associated with each relevant category. Therefore, category-level order counts overlap and should not be added to calculate unique marketplace orders.

Delivery performance was measured using actual delivery dates compared with estimated delivery dates. Category-level associations do not establish that a product category causes delivery delays. Small-sample categories require cautious interpretation.

## 28. State-wise Order Cancellation Analysis

### Business Objective

To identify states with higher order cancellation rates and understand regional differences in order cancellations.

### Methodology

- Merged order records with customer state information using `customer_id`.
- Calculated total orders and canceled orders for each state.
- Calculated cancellation percentage using:

  `Cancellation Rate = (Canceled Orders / Total Orders) × 100`

- Sorted states by cancellation percentage in descending order.

### Key Findings

- RR recorded the highest cancellation rate at **2.17%**, based on 46 orders.
- SP recorded the highest number of cancellations, with **327 canceled orders** out of 41,746 orders (0.78%).
- RJ recorded 86 cancellations, with a cancellation rate of 0.67%.
- RO recorded a cancellation rate of 1.19%, based on 253 orders.
- AP, AM, AC and RN recorded zero cancellations in the dataset.
- Overall cancellation rate was approximately **0.63%**, based on 625 canceled orders out of 99,441 orders.

### Business Insights

- States with higher cancellation percentages may require further investigation, but smaller order volumes can make their rates less stable.
- SP has the highest cancellation count because it also has the largest order volume.
- Cancellation count and cancellation percentage provide different perspectives and should be evaluated together.

### Business Recommendations

- Investigate the reasons behind cancellations in states with relatively higher cancellation rates.
- Monitor cancellation counts alongside cancellation percentages in high-volume states such as SP and RJ.
- Review regional operational factors before making state-specific business decisions.

**Visualization:** Horizontal bar chart showing state-wise order cancellation percentage.

### Analysis Limitation

- This analysis identifies regional differences but does not establish the reasons behind cancellations.
- States with relatively few orders should be interpreted cautiously.
- Further investigation using payment, seller and order-status information may help identify possible cancellation factors.

## 29. Day-wise Order Trend Analysis

### Business Objective

To identify which days of the week receive the highest and lowest order volumes.

### Methodology

- Extracted weekday names from `order_purchase_timestamp`.
- Grouped orders by weekday.
- Counted unique orders for each day.
- Arranged weekdays in Monday-to-Sunday order.

### Key Findings

| Day | Total Orders |
|---|---:|
| Monday | 16,196 |
| Tuesday | 15,963 |
| Wednesday | 15,552 |
| Thursday | 14,761 |
| Friday | 14,122 |
| Saturday | 10,887 |
| Sunday | 11,960 |

- Monday recorded the highest order volume with **16,196 orders**.
- Saturday recorded the lowest order volume with **10,887 orders**.
- Tuesday recorded 15,963 orders, followed by Wednesday with 15,552.
- Sunday recorded 11,960 orders, exceeding Saturday's order volume.
- Weekdays generally recorded higher order volumes than weekends.

### Business Insights

- Customer ordering activity was comparatively stronger during weekdays.
- Monday showed the highest ordering activity.
- Weekend ordering activity was relatively lower, particularly on Saturday.

### Business Recommendations

- Evaluate weekday-specific promotional opportunities.
- Consider targeted weekend campaigns to improve customer engagement.
- Use weekday order patterns to support inventory and operational planning.

**Visualization:** Bar chart showing total orders across Monday to Sunday.

### Analysis Limitation

- This analysis identifies ordering patterns but does not explain the reasons behind customer behaviour.
- The findings represent the observed dataset period and may not reflect future seasonal or annual patterns.

## 30. Hour-wise Order Trend Analysis

### Business Objective

To identify peak ordering hours and understand customer ordering patterns throughout the day.

### Methodology

- Extracted the hour from `order_purchase_timestamp`.
- Grouped orders into 24 hourly intervals (00:00–23:00).
- Counted unique orders for each hour.
- Arranged hourly records in chronological order.

### Key Findings

- 4 PM (16:00) recorded the highest order volume with **6,675 orders**.
- 11 AM recorded 6,578 orders.
- 2 PM recorded 6,569 orders.
- **5 AM (05:00) recorded the lowest order volume with 188 orders.**
- Ordering activity was comparatively high from morning to late evening.
- Early morning hours recorded relatively low order volumes.

### Business Insights

- Afternoon and evening hours showed stronger customer ordering activity.
- 4 PM emerged as the peak ordering hour.
- Early morning hours showed comparatively lower activity.

### Business Recommendations

- Consider aligning customer support resources with peak ordering hours.
- Evaluate promotional campaigns during high-activity periods.
- Use hourly demand patterns to support operational planning.

**Visualization:** Line chart showing hourly order volume across all 24 hours.

### Analysis Limitation

- This analysis identifies ordering patterns but does not establish the reasons behind them.
- Results represent the observed dataset period and may vary across seasons or promotional periods.

## 31. Order Processing Time Analysis

### Business Objective

To measure the time taken between order approval and carrier handover and identify potential delays in the order processing stage.

### Methodology

- Selected `order_approved_at` and `order_delivered_carrier_date` timestamps.
- Converted both columns into datetime format.
- Excluded records with missing timestamps.
- Calculated elapsed time between approval and carrier handover in hours.
- Excluded negative processing durations.
- Calculated descriptive statistics, including mean, median, minimum and maximum.

### Key Findings

- Total orders analysed: **96,285**.
- Average processing time: **68.62 hours**.
- Median processing time: **44.44 hours**.
- Minimum processing time: 0 hours.
- Maximum processing time: **3,018.30 hours**.
- 25% of orders were handed over within 21.64 hours.
- 75% of orders were handed over within 86.98 hours.

### Business Insights

- The average processing time was higher than the median, indicating a right-skewed distribution.
- Some orders experienced substantially longer approval-to-handover durations.
- The maximum processing duration represents a potential area for further investigation.

### Business Recommendations

- Investigate orders with unusually long approval-to-handover durations.
- Review order preparation and carrier handover processes.
- Monitor processing-time performance to identify operational improvement opportunities.

**Visualization:** Histogram with KDE curve showing the distribution of order processing time.

### Analysis Limitation

- Approval-to-carrier handover duration represents the elapsed time between two recorded timestamps; it does not directly measure seller-only processing time.
- Missing timestamps were excluded.
- Long durations may reflect operational delays or unusual cases and require further investigation before conclusions are drawn.

## 32. Review Submission Delay Analysis

### Business Objective

To understand how long customers take to submit reviews after receiving their orders.

### Methodology

- Merged order reviews with order delivery timestamps using `order_id`.
- Used `review_answer_timestamp` as the actual review submission time.
- Calculated the difference between review submission and delivery timestamps in days.
- Identified negative delays and unusually high delay observations.
- Excluded negative delays from the valid delay summary.
- Visualized the distribution for delays between 0 and 30 days.

### Key Findings

- Valid review records analysed: **91,564**
- Negative delay records: **4,795**
- Average review submission delay: **3.59 days**
- Median review submission delay: **2.02 days**
- 75th percentile: **3.55 days**
- Maximum observed delay: **518.98 days**

### Business Insights

- Customers generally submit reviews within a few days after delivery.
- The average delay is higher than the median, indicating a right-skewed distribution.
- A small number of unusually long delays increase the overall average.
- Negative delay records indicate inconsistencies between recorded delivery and review submission timestamps and require cautious interpretation.

### Business Implication

Review collection and feedback reminders could be planned around the first few days after successful delivery, when most customers are likely to submit feedback.

### Limitations

- Negative delay records were excluded from valid delay statistics.
- Extremely high delays were retained and may influence the average.
- The 0–30 day visualization focuses on the main distribution, not the complete range.
- Timestamp inconsistencies do not necessarily establish which recorded event is incorrect.

---

## 33. Key Business Insights

The analysis produced the following major findings:

### 1. Strong Delivered-Order Proportion

Approximately 97.02% of all orders reached delivered status. Among delivered orders with complete required dates, 91.89% were delivered on time.

### 2. Customer Retention Opportunity

Approximately 96.88% of customers placed only one order, while just 3.12% were repeat customers.

This highlights an opportunity to investigate repeat-purchase behaviour.

### 3. Category Sales Concentration

Health & Beauty and Watches & Gifts were the top two categories by total item sales value.

### 4. High-Spending Customer Contribution

Only 7.97% of analysed customers belonged to the high-spending segment, yet they contributed 34.35% of total customer spending.

### 5. Geographic Concentration

São Paulo, Rio de Janeiro, and Minas Gerais together represented approximately 66.54% of unique customers and 62.56% of total recorded payment value.

### 6. Spending Distribution

Average customer spending was higher than median spending, indicating that a smaller group of high-spending customers influenced the overall average.

### 7. Monthly Business Activity

November 2017 recorded both the highest monthly order volume and the highest monthly total payment value in the analysed period.

### 8. Delivery and Customer Satisfaction

Late-delivery orders had a substantially lower average review score (2.57) compared with on-time orders (4.29). This indicates a strong association between delivery performance and customer satisfaction.

### 9. Seller Sales Concentration

Approximately 17.58% of sellers contributed 80% of total marketplace item sales. Seller contribution should therefore be monitored alongside operational performance.

### 10. Freight Cost Patterns

Heavier and larger products were associated with higher freight costs. Product weight and dimensions are useful factors to consider when examining shipping expenses.

### 11. Payment Behaviour

Credit cards were the dominant payment method by order volume and had the highest average payment value among the major payment methods.

### 12. Order Timing Patterns

Monday recorded the highest order volume, while Saturday recorded the lowest. The highest hourly order volume occurred at 4 PM.

### 13. Operational Processing Time

The median approval-to-carrier handover time was 44.44 hours. The right-skewed distribution indicates that some orders had substantially longer processing durations.

### 14. Review Submission Behaviour

The median review submission delay was 2.02 days. Most valid review submissions occurred relatively soon after delivery, although a small number of long delays increased the average.

## 34. Business Recommendations

Based on the observed findings, the following areas deserve further business investigation:

### 1. Investigate Customer Retention

Examine why most customers placed only one order. Further analysis could explore repeat purchasing by category, time period, and customer segment.

### 2. Study High-Spending Customer Behaviour

Investigate which product categories and purchasing patterns are associated with high customer spending.

### 3. Monitor Leading Product Categories

Evaluate the performance of Health & Beauty and Watches & Gifts to understand their contribution to overall item sales value.

### 4. Evaluate Geographic Markets

Study customer acquisition, payment value, and operational performance across major states, especially São Paulo, Rio de Janeiro, and Minas Gerais.

### 5. Monitor Order Fulfilment

Although the delivered-order proportion was high, cancelled, unavailable, and other non-delivered statuses should be monitored separately to identify operational improvement opportunities.

### 6. Investigate Delivery Delays

Examine states, sellers, and product categories with comparatively higher late-delivery percentages. Consider logistics and destination factors before assigning responsibility.

### 7. Monitor Seller Performance

Track seller sales contribution, customer satisfaction, and delivery performance together. Investigate high-volume sellers with comparatively lower review scores or higher late-delivery percentages.

### 8. Examine Freight Cost Patterns

Study the relationship between product weight, dimensions, basket size, and freight cost to identify possible shipping-efficiency opportunities.

### 9. Understand Payment Behaviour

Monitor payment-method usage and installment patterns to understand differences in customer transaction behaviour.

### 10. Improve Review Collection Monitoring

Use review submission timing to understand when customers typically provide feedback and evaluate the timing of review reminders.

These recommendations are investigation opportunities based on descriptive findings, not proven causal explanations.

## 35. Analysis Limitations

The following limitations should be considered when interpreting the results:

1. **Dataset Observation Period:** Very low order activity in the final observed months may reflect the dataset collection period rather than an actual business decline.

2. **Payment Value Definition:** Payment value is not equivalent to profit or net revenue and may include freight.

3. **Category Data:** A total of 1,603 order-item records with missing original and translated category names were excluded from category-level sales aggregation.

4. **Customer Spending Coverage:** One order without a payment record was excluded from the spending analysis, resulting in one customer being absent from that analysis.

5. **Outlier Classification:** The IQR method identifies statistically unusual spending values. These values were retained and should not automatically be considered errors.

6. **Customer Segmentation:** High-spending and regular-spending groups were defined using total spending, so their spending differences are partly inherent in the segmentation rule.

7. **Descriptive Analysis:** The findings describe observed patterns and associations. They do not establish causal relationships.

8. **Geographic Payment Analysis:** One order without a corresponding payment record was excluded when calculating state-level payment values.

9. **Delivery Analysis:** Eight delivered orders were excluded from the overall delivery performance calculation because required date information was missing.

10. **Review Analysis:** Review scores are associated with orders. They do not necessarily represent direct ratings of individual products or sellers.

11. **Seller Analysis:** Orders containing multiple sellers may associate the same order-level review score or delivery outcome with more than one seller.

12. **Payment Method Analysis:** Orders involving multiple payment methods may appear in more than one payment-type group.

13. **Product Dimensions:** Calculated product volume is not equivalent to actual volumetric shipping weight.

14. **Processing Time:** Approval-to-carrier handover duration does not directly measure seller-only processing time.

15. **Review Submission Delay:** Negative timestamp differences were excluded from valid delay statistics, while unusually high positive delays were retained. These observations require cautious interpretation.

16. **Small Sample Sizes:** Some state, seller, category, and payment groups have relatively few observations. Their averages and percentages may be less stable.

## 36. Conclusion

The Exploratory Data Analysis provided an overview of the Olist Brazilian E-Commerce business across order activity, payment patterns, product category performance, customer purchasing behaviour, customer spending, geographic markets, seller performance, customer satisfaction, delivery efficiency, and operational timing.

The findings highlighted a high delivered-order proportion, a low repeat-customer proportion, meaningful contribution from high-spending customers, category-level sales differences, and geographic concentration in Brazil's leading states.

The analysis also identified an association between delivery delays and lower customer review scores, differences in seller-associated performance, and relationships between product characteristics and freight costs.

Order timing, processing duration, and review submission patterns provided additional insight into customer activity and operational processes.

Overall, this EDA phase establishes a foundation for further business analysis, customer retention investigation, operational monitoring, and future dashboard development using SQL and Power BI.

---

**Project:** Olist Brazilian E-Commerce Data Analysis  
**Phase:** Exploratory Data Analysis (EDA)  
**Script:** `03_exploratory_data_analysis.py`  
**Input:** `data/row/cleaned/`  
**Tools:** Python, Pandas, NumPy, Matplotlib, Seaborn