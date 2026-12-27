import pandas as pd
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_DATA_DIR = PROJECT_ROOT / "data" / "row"
CLEANED_DATA_DIR = RAW_DATA_DIR / "cleaned"
CLEANED_DATA_DIR.mkdir(parents=True, exist_ok=True)


customers = pd.read_csv(
    RAW_DATA_DIR / "olist_customers_dataset.csv"
)

print("Original Customers Shape:", customers.shape)
print("Missing value before cleaning:")
print(customers.isnull().sum())
print("Duplicated Value:")
print(customers.duplicated().sum())
print("Duplicate Customer Ids")
print(customers["customer_id"].duplicated().sum())
print("\nCustomers Data Type")
print(customers.dtypes)
customers["customer_zip_code_prefix"] = (
    customers["customer_zip_code_prefix"].astype(str).str.zfill(5)
)

print(customers.dtypes)
print(
    "ZIP Prefix Length Distribution:"
)
print(
    customers["customer_zip_code_prefix"]
    .str.len()
    .value_counts()
)
customers.to_csv(
    CLEANED_DATA_DIR / "olist_customers_dataset.csv",
    index=False
)

print("\nCleaned Customers Dataset Saved Successfully!")

# Order dataset cleaning

orders = pd.read_csv(RAW_DATA_DIR / "olist_orders_dataset.csv")
date_columns = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]
for columns in date_columns:
    orders[columns] = pd.to_datetime(orders[columns],errors="coerce")
print("\nOrders Data Types After Date Conversion:")
print(orders.dtypes)

print("\nMissing Values After Date Conversion:")
print(orders[date_columns].isnull().sum())
orders.to_csv(
    CLEANED_DATA_DIR / "olist_orders_dataset.csv",
    index=False
)

print("\nCleaned Orders Dataset Saved Successfully!")   

# Order Items Dataset Cleaning

order_items = pd.read_csv(RAW_DATA_DIR / "olist_order_items_dataset.csv")
print("Original Order Items Shape:")
print(order_items.shape)
print("\n Shiping limit date data before cleaning")
print(order_items["shipping_limit_date"].dtype)
# Convert Shipping Limit Date into Datetime

order_items["shipping_limit_date"] = pd.to_datetime(
    order_items["shipping_limit_date"],
    errors="coerce"
)

print("\nShipping Limit Date Data Type After Cleaning:")
print(order_items["shipping_limit_date"].dtype)

print("\nMissing Values in Shipping Limit Datte:")
print(order_items["shipping_limit_date"].isnull().sum())
order_items.to_csv(
    CLEANED_DATA_DIR / "olist_order_items_dataset.csv",
    index=False
)

print("\nCleaned Order Items Dataset Saved Successfully!")

#order payment dataset cleaning
order_payments = pd.read_csv(RAW_DATA_DIR / "olist_order_payments_dataset.csv")
print("Original Order Payment data Shape:",order_payments.shape)
print("Original Order payments data type")
print(order_payments.dtypes)
print("\n Missing value in order payments ")
print(order_payments.isnull().sum())

order_payments.to_csv(
    CLEANED_DATA_DIR / "olist_order_payments_dataset.csv",
    index=False
)

print("\nCleaned Order Payments Dataset Saved Successfully!")

#Order Reviews Data Set Cleaning
order_reviews = pd.read_csv(
    RAW_DATA_DIR / "olist_order_reviews_dataset.csv"
) 
# Convert review date columns into datetime
review_date_columns = [
    "review_creation_date",
    "review_answer_timestamp"
]
for column in review_date_columns:
    order_reviews[column]= pd.to_datetime(
        order_reviews[column],
        errors="coerce"
    )
print("\nReview Date Data Types After Cleaning:")
print(order_reviews[review_date_columns].dtypes)

print("\nMissing Values in Review Date Columns:")
print(order_reviews[review_date_columns].isnull().sum())
order_reviews.to_csv(
    CLEANED_DATA_DIR / "olist_order_reviews_dataset.csv",
    index=False
)

print("\nCleaned Order Reviews Dataset Saved Successfully!")

# Products Dataset Cleaning

products = pd.read_csv(
    RAW_DATA_DIR / "olist_products_dataset.csv"
)

# Inspect products with missing category information

missing_product_info = products[
    products["product_category_name"].isnull()
]

print("\nProducts With Missing Category Information:")
print(missing_product_info.head(10).to_string(index=False))
# Inspect products with missing weight

missing_weight_products = products[
    products["product_weight_g"].isnull()
]

print("\nProducts With Missing Weight:")
print(missing_weight_products.to_string(index=False))
products["product_id"] = products["product_id"].astype(str)

print("\nProduct ID Data Type After Cleaning:")
print(products["product_id"].dtype)
products.to_csv(
    CLEANED_DATA_DIR / "olist_products_dataset.csv",
    index=False
)

print("\nCleaned Products Dataset Saved Successfully!")
#Seller Dataset claeaning 
sellers = pd.read_csv(
     RAW_DATA_DIR / "olist_sellers_dataset.csv"
)
sellers["seller_zip_code_prefix"] = sellers["seller_zip_code_prefix"].astype(str).str.zfill(5)
print("\nSeller Code Prefix After Cleaning Data type ")
print(sellers["seller_zip_code_prefix"].dtype)
print("\n Seller Zip Prefix length Distribution")
print(sellers["seller_zip_code_prefix"].str.len().value_counts())
sellers.to_csv(
    CLEANED_DATA_DIR / "olist_sellers_dataset.csv",
    index=False
)

print("\nCleaned Sellers Dataset Saved Successfully!")
# Geolocation Dataset Cleaning

geolocation = pd.read_csv(
    RAW_DATA_DIR / "olist_geolocation_dataset.csv"
)

geolocation["geolocation_zip_code_prefix"] = (
    geolocation["geolocation_zip_code_prefix"].astype(str).str.zfill(5)
)

print("\nGeolocation ZIP Prefix Data Type After Cleaning:")
print(geolocation["geolocation_zip_code_prefix"].dtype)

print("\nGeolocation ZIP Prefix Length Distribution:")
print(geolocation["geolocation_zip_code_prefix"].str.len().value_counts())
# Remove exact duplicate rows
geolocation = geolocation.drop_duplicates()

print("\nGeolocation Shape After Removing Exact Duplicates:")
print(geolocation.shape)
# Identify coordinates outside approximate Brazil boundaries

invalid_coordinates = geolocation[
    (geolocation["geolocation_lat"] < -35) |
    (geolocation["geolocation_lat"] > 6) |
    (geolocation["geolocation_lng"] < -75) |
    (geolocation["geolocation_lng"] > -28)
]

print("\nCoordinates Outside Approximate Brazil Boundaries:")
print(invalid_coordinates.to_string(index=False))

print("\nTotal Records Outside Boundaries:")
print(len(invalid_coordinates))
# Save cleaned Geolocation dataset

geolocation.to_csv(
    CLEANED_DATA_DIR / "olist_geolocation_dataset.csv",
    index=False
)

print("\nCleaned Geolocation Dataset Saved Successfully!")
# Product Category Translation Dataset Cleaning

category_translation = pd.read_csv(
    RAW_DATA_DIR / "product_category_name_translation.csv"
)

print("\nProduct Category Translation Dataset Info:")
print(category_translation.info())

print("\nProduct Category Translation Dataset Sample:")
print(category_translation.head())
# Save cleaned Product Category Translation dataset

category_translation.to_csv(
    CLEANED_DATA_DIR / "product_category_name_translation.csv",
    index=False
)

print("\nCleaned Product Category Translation Dataset Saved Successfully!")

