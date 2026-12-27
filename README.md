# Olist Brazilian E-Commerce Analytics

An end-to-end data analytics portfolio project using the Olist Brazilian E-Commerce Public Dataset. The project investigates customer behaviour, order trends, payment patterns, product category performance, delivery operations, customer reviews, seller performance, and freight behaviour.

**Current implementation:** Python data understanding, cleaning, EDA, 32 analysis visualizations, investigation notes, cleaning documentation, and a detailed EDA report. MySQL schema/query scripts and a Power BI model/DAX/dashboard build kit are included as the next project phases.

> **Metric definitions:** `payment_value` is recorded customer payment value, not company profit. `order_items.price` is item sales value, not profit. Review and seller metrics are associations and should not be interpreted as proof of causation.

## Project Highlights

- Analysed 99,441 orders and 96,096 unique customer identities.
- 96,478 orders (97.02%) reached delivered status.
- November 2017 recorded the highest monthly order volume: 7,544 orders.
- November 2017 recorded the highest monthly total payment value: R$1,194,882.80.
- Health & Beauty had the highest item sales value: R$1,258,681.34.
- 2,997 customers (3.12%) were repeat customers.
- High-spending customers represented approximately 7.97% of analysed customers and contributed 34.35% of customer spending.
- Among delivered orders with complete required dates, 91.89% were on time and 8.11% were late.
- Late-delivery orders had a lower average review score than on-time orders (2.57 vs 4.29).
- Approximately 17.58% of sellers contributed 80% of item sales value.

See `Documentation/03_EDA_Analysis_Report.md` for methodology, detailed tables, interpretation, recommendations, and limitations.

## Technology Stack

- Python 3
- Pandas and NumPy
- Matplotlib and Seaborn
- MySQL 8.0 (SQL phase)
- Microsoft Power BI Desktop (dashboard phase)

## Repository Structure

```text
Olist_Brazilian_Ecommerce_Analytics/
├── data/
│   ├── README.md
│   └── row/
│       └── cleaned/
├── scripts/
│   ├── 01_data_understanding.py
│   ├── 02_data_cleaning.py
│   └── 03_exploratory_data_analysis.py
├── visualizations/
│   └── 32 PNG charts
├── Documentation/
│   ├── 01_Data_Investigation_Notes.md
│   ├── 02_Data_Cleaning_Documentation.md
│   ├── 03_EDA_Analysis_Report.md
│   ├── 04_Data_Dictionary.md
│   ├── 05_Final_QA_Checklist.md
│   └── Reference/
├── SQL/
│   ├── 01_create_schema.sql
│   ├── 02_business_analysis_queries.sql
│   ├── 03_data_validation.sql
│   └── README.md
├── PowerBI/
│   ├── DAX_Measures.dax
│   ├── Olist_Analytics_Theme.json
│   └── README.md
├── .gitignore
├── requirements.txt
└── README.md
```

## Analysis Coverage

The Python EDA contains 32 business analysis areas:

1. Monthly order trend
2. Order status distribution
3. Monthly total payment value
4. Product category sales
5. Customer purchase behaviour
6. Customer spending distribution
7. IQR-based spending outlier analysis
8. Customer segment comparison
9. Customer geographic distribution
10. State-wise total payment value
11. Average payment per customer by state
12. Overall delivery performance
13. State-wise delivery performance
14. Review score vs delivery performance
15. Monthly customer review trend
16. Category-wise customer satisfaction
17. Seller performance and sales concentration
18. Seller-wise customer satisfaction
19. Seller-wise delivery performance
20. Order basket size vs item value and freight
21. Payment installments vs payment value
22. Product weight vs freight
23. Product dimensions vs freight
24. Payment type vs payment value
25. Payment type vs customer satisfaction
26. Product category vs delivery performance
27. State-wise order cancellation
28. Day-wise order trend
29. Hour-wise order trend
30. Order processing time
31. Review submission delay
32. Supporting sub-analyses and validation checks documented in the EDA report

## Selected Visualizations

### Monthly Order Trend
![Monthly Order Trend](visualizations/01_monthly_order_trend.png)

### Order Status Distribution
![Order Status Distribution](visualizations/02_order_status_distribution.png)

### Monthly Payment Value
![Monthly Payment Value](visualizations/03_monthly_total_payment_value_trend.png)

### Product Category Sales
![Product Category Sales](visualizations/04_top_10_product_categories_by_sales.png)

### Customer Spending Distribution
![Customer Spending](visualizations/06_customer_spending_distribution.png)

### Delivery and Customer Satisfaction
![Delivery and Satisfaction](visualizations/13_customer_satisfaction_by_delivery_status.png)

### Seller Sales Concentration
![Seller Sales Concentration](visualizations/16_seller_sales_concentration_pareto_analysis.png)

### State-wise Cancellation
![State-wise Cancellation](visualizations/28_state_wise_order_cancellation_percentage.png)

All 32 chart images are in the `visualizations/` folder.

## Data Source and Setup

The project uses the **Olist Brazilian E-Commerce Public Dataset** available on Kaggle:

https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce

The CSV files are not tracked in this Git repository because the geolocation data is large. Download the dataset and place the nine original CSV files in `data/row/` using their original filenames. The cleaned CSVs are generated in `data/row/cleaned/`.

### 1. Create a Python environment

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

### 2. Run the scripts in order

From the project root:

```bash
python scripts/01_data_understanding.py
python scripts/02_data_cleaning.py
python scripts/03_exploratory_data_analysis.py
```

The EDA script saves chart images automatically to `visualizations/` and displays charts when run in an interactive environment.

## MySQL Phase

The `SQL/` folder contains:
- MySQL 8.0 schema for all nine datasets.
- Business analysis queries using joins, CTEs, aggregations, and window functions.
- CSV import instructions and expected row counts.

Follow `SQL/README.md`. SQL scripts are provided but must be executed in a local MySQL 8.0 environment to validate the database import and query results.

## Power BI Phase

The `PowerBI/` folder contains:
- Recommended table relationships and model grain.
- Core DAX measures.
- Suggested three-page dashboard layout.
- Metric validation checklist.

A native Power BI `.pbix` file is not included yet. Open Power BI Desktop, load the cleaned CSV files, build the relationships and measures using `PowerBI/README.md`, validate the KPIs, and save the report as `PowerBI/Olist_Ecommerce_Analytics.pbix`.

## Important Analytical Limitations

- Payment value is not profit or net revenue.
- Item sales value is not profit.
- Multiple payment, item, and review rows can exist for one order; raw fact tables must not be joined together without aggregation.
- Some orders have missing lifecycle timestamps; delivery metrics use only records with the required dates.
- Some product categories and dimensions are missing; category and freight analyses use valid records only.
- Review scores linked to sellers/categories are order-associated review measures, not direct product/seller ratings.
- Associations between delivery and review scores do not establish causation.
- Geolocation ZIP prefixes can map to multiple coordinates and should not be treated as unique keys.

## Author Notes

This repository is a portfolio project for demonstrating data investigation, cleaning, exploratory analysis, business interpretation, SQL querying, and dashboard design. Findings are descriptive and based on the supplied public dataset.
