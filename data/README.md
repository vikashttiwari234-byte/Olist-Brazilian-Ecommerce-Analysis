# Dataset Setup

This project uses the **Olist Brazilian E-Commerce Public Dataset**:

https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce

## Required folder layout

Place the nine original CSV files directly in `data/row/` with their original filenames:

- `olist_customers_dataset.csv`
- `olist_orders_dataset.csv`
- `olist_order_items_dataset.csv`
- `olist_order_payments_dataset.csv`
- `olist_order_reviews_dataset.csv`
- `olist_products_dataset.csv`
- `olist_sellers_dataset.csv`
- `olist_geolocation_dataset.csv`
- `product_category_name_translation.csv`

Run `python scripts/02_data_cleaning.py` from the project root. The cleaned files will be created in `data/row/cleaned/`.

The CSV datasets are excluded from GitHub because the geolocation file is large. Keep the dataset files locally; do not rename the source files.
