import pandas as pd
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_DATA_DIR = PROJECT_ROOT / "data" / "row"

customers = pd.read_csv(RAW_DATA_DIR / "olist_customers_dataset.csv"
    
)
orders = pd.read_csv(RAW_DATA_DIR / "olist_orders_dataset.csv"
    
)
print("Customers Data:",customers.shape)
print("Orders Data:",orders.shape)
print(customers.head())
print(orders.head())
print(customers.info())
print(customers.isnull().sum())
print("Total Duplicate Row:",customers.duplicated().sum())
print("Unique customers IDs:",customers["customer_id"].nunique())
print("Total Customers Recordes",len(customers))
print('Actual Unique customers IDs:',customers["customer_unique_id"].nunique())
customer_counts = customers["customer_unique_id"].value_counts()
print(customer_counts.head(10))
print("Unique States:",customers["customer_state"].nunique())
print(customers["customer_state"].value_counts().head(10))
print(orders.info())
print(orders.isnull().sum())
print(orders["order_status"].value_counts())
print(orders.groupby("order_status")["order_delivered_customer_date"]
      .apply(lambda x : x.isnull().sum()))
delivered_missing = orders[
    (orders["order_status"]=="delivered")&
    (orders["order_delivered_customer_date"].isnull())
]    
print(delivered_missing)
print(
    delivered_missing[
        [
            "order_id",
            "order_status",
            "order_purchase_timestamp",
            "order_approved_at",
            "order_delivered_carrier_date",
            "order_delivered_customer_date",
            "order_estimated_delivery_date"
        ]
    ].to_string(index=False)
)
print("Total Orders:",len(orders))
print("Unique Order IDs:",orders["order_id"].nunique())
print("Duplicate Order IDs;",orders.duplicated().sum())
print("Unique customer IDs in Customers:",customers["customer_id"].nunique())
print("Unique customer IDs in Orders:",orders["customer_id"].nunique())
print("Oeders 'customers Ids' not found in customers:",(~orders["customer_id"].isin(customers["customer_id"])).sum())
customer_frequency = customers["customer_unique_id"].value_counts()
print(customer_counts[customer_counts>1].head(10))
customer_orders = customers.merge(
    orders,
    on="customer_id",
    how="inner"
)

print(
    customer_orders.groupby("customer_unique_id")["order_id"]
    .nunique()
    .sort_values(ascending=False)
    .head(10)
)
orders_per_customer = customer_orders.groupby(
    "customer_unique_id"
)["order_id"].nunique()
repeat_customers = orders_per_customer[
    orders_per_customer >= 2]
total_customers = len(orders_per_customer)
repeat_count = len(repeat_customers)
repeat_rate = (repeat_count / total_customers) * 100
print("Total Unique Customers:", total_customers)
print("Repeat Customers:", repeat_count)
print("Repeat Customer Rate:", round(repeat_rate, 2), "%")
import pandas as pd

order_items = pd.read_csv(
    RAW_DATA_DIR / "olist_order_items_dataset.csv"
)

print("Order Items Shape:", order_items.shape)

print("\nFirst 5 Rows:")
print(order_items.head())
print("\nShape:",order_items.shape)
print("\nInformation:",order_items.info())
print("\nMissing value:",order_items.isnull().sum())
print("\n Duplicate Row:",order_items.duplicated().sum())
# Unique orders
print("Total Unique Orders:", order_items["order_id"].nunique())

# Unique order-item combinations
print(
    "Unique Order-Item Combinations:",
    order_items[["order_id", "order_item_id"]].drop_duplicates().shape[0]
)

# Items per order
items_per_order = order_items.groupby("order_id")["order_item_id"].nunique()

print("\nMaximum Items in One Order:", items_per_order.max())

print("\nItems per Order Distribution:")
print(items_per_order.value_counts().sort_index())
print("Price Statistics")
print(order_items["price"].describe())
print("\nFreight Value Statistics:")
print(order_items["freight_value"].describe())
print("price freight correlation")
correlation = order_items["price"].corr(order_items["freight_value"])
print(round(correlation,3))
print("\n Unique Products:",order_items["product_id"].nunique())
print("Unique Sallers:",order_items["seller_id"].nunique())

print("Unique Order ids:",order_items["order_id"].nunique())
missing_orders = order_items[
    ~order_items["order_id"].isin(orders["order_id"])
]

print("Order IDs not found in Orders table:", len(missing_orders))
order_payments = pd.read_csv(
    RAW_DATA_DIR / "olist_order_payments_dataset.csv"
)

print("Order Payments Shape:", order_payments.shape)

print("\nFirst 5 Rows:")
print(order_payments.head())
print("payment infromation")
print(order_payments.info())
print("Missing Values:",order_payments.isnull().sum())
print("Duplicate Row:",order_items.duplicated().sum())
print("payment method distribution")
print(order_payments["payment_type"].value_counts())
print("\nunique payment method")
print(order_payments["payment_type"].nunique())
payment_percentage = order_payments["payment_type"].value_counts(normalize=True)*100
print("payment method percentage")
print(payment_percentage.round(2))
print("Payment Installments Distribution:")

print(
    order_payments["payment_installments"]
    .value_counts()
    .sort_index()
)
installment_percentage = (
    order_payments["payment_installments"]
    .value_counts(normalize=True)
    .sort_index() * 100
)

print("Installment Percentage:")
print(installment_percentage.round(2))
print("Payment Value Analysis")
print(order_payments["payment_value"].describe())
zero_payments = order_payments[
    order_payments["payment_value"] == 0
]
print("Zero Payment Records", len(zero_payments))
print("\n Zero Payments Details")
print(zero_payments)
zero_payment_orders = zero_payments.merge(
    orders,
    on="order_id",
    how="left"
)

print(zero_payment_orders[
    ["order_id", "payment_type", "payment_value", "order_status"]
])
zero_payment_order_ids = zero_payments["order_id"].unique()

related_payments = order_payments[
    order_payments["order_id"].isin(zero_payment_order_ids)
]

print(
    related_payments.sort_values(
        ["order_id", "payment_sequential"]
    ).to_string(index=False)
)
payment_summary = related_payments.groupby("order_id").agg(
    total_payment=("payment_value", "sum"),
    payment_records=("payment_value", "count")
).reset_index()

payment_summary = payment_summary.merge(
    orders[["order_id", "order_status"]],
    on="order_id",
    how="left"
)

print(payment_summary.to_string(index=False))
unmatched_payments = order_payments[
    ~order_payments["order_id"].isin(orders["order_id"])
]

print("Unmatched Payment Records:", len(unmatched_payments))
print(unmatched_payments)

# ORDER REVIEWS DATASET

order_reviews = pd.read_csv(
    RAW_DATA_DIR / "olist_order_reviews_dataset.csv"
)

print("Dataset Shape:", order_reviews.shape)

print("\nColumns:")
print(order_reviews.columns)

print("\nFirst 5 Records:")
print(order_reviews.head())

print("Missing Vlaue ")
print(order_reviews.isnull().sum())
print("percenteage of missing value ")
print((order_reviews.isnull().sum()/len(order_reviews))*100)
print("Duplicate Row:",order_reviews.duplicated().sum())
print("Duplicate Row IDs:",order_reviews["review_id"].duplicated().sum())
duplicate_review_ids = order_reviews[order_reviews["review_id"].duplicated(keep=False)]
print("Total Review Records With Repeated Review IDs ")
print(len(duplicate_review_ids))
print("\n Repeated Review Ids Details")
print(
    duplicate_review_ids
      .sort_values("review_id")
      .head(15)
      .to_string(index=False)
)
duplicate_review_ids = order_reviews[
    order_reviews["review_id"].duplicated(keep=False)
]

review_columns = [
    "review_score",
    "review_comment_title",
    "review_comment_message",
    "review_creation_date",
    "review_answer_timestamp"
]

print(
    "Repeated Review IDs with Different Review Details:",
    duplicate_review_ids
    .groupby("review_id")[review_columns]
    .nunique(dropna=False)
    .gt(1)
    .any(axis=1)
    .sum()
)
print("Reviews Score Distribution")
print(order_reviews["review_score"].value_counts().sort_index())
print("Review Score Percentage")
print(
    order_reviews["review_score"]
    .value_counts(normalize=True)
    .sort_index()*100
)
unmatch_review = order_reviews[
    ~order_reviews["order_id"].isin(orders["order_id"])
]
print("unmatch review records:",len(unmatch_review))

products = pd.read_csv(
    RAW_DATA_DIR / "olist_products_dataset.csv"
)

print("Products Dataset Shape:", products.shape)

print("\nProducts Dataset Columns:")
print(products.columns)

print("\nFirst 5 Records:")
print(products.head())
print("product missing value")
print(products.isnull().sum())
print("missing value percentage")
print((products.isnull().sum()/len(products)*100 ))

print("Total Duplicate Row")
print(products.duplicated().sum())
print("Duplicate Products IDs")
print(products["product_id"].duplicated().sum())

print("Total Unique Product Categoeries")
print(products["product_category_name"].nunique())
print("\n Products Per Category")
print(products["product_category_name"].value_counts())
print("\n Top 10 Prodcut Categories")
print(products["product_category_name"].value_counts().head(10))
print("Products Dataset Information:")
print(products.info())
print("Product Numeric Columns Summary:")
print(products.describe())
print(products[
    ["product_weight_g"]
].describe())
unmatched_order_products = order_items[
    ~order_items["product_id"].isin(products["product_id"])
]
print("Unmatched Products Records",len(unmatched_order_products))

sellers = pd.read_csv(
    RAW_DATA_DIR / "olist_sellers_dataset.csv"
)

print("Sellers Dataset Shape:", sellers.shape)
print("\nFirst 5 Records:")
print(sellers.head())
print("Missing value")
print(sellers.isnull().sum())
print("Missing value Percentage")
print((sellers.isnull().sum()/len(sellers)*100))
print("Total Duplicate Row")
print(sellers.duplicated().sum())
print("Duplicate seller IDs")
print(sellers["seller_id"].duplicated().sum())
print("Unique Sellers:",sellers["seller_state"].nunique())
print("\n Sellers per state")
print(sellers["seller_state"].value_counts())
print("\n Top 10 Sellers")
print(sellers["seller_state"].value_counts().head(10))
print("Total Unique Cities:")
print(sellers["seller_city"].nunique())

print("\nTop 10 Seller Cities:")
print(sellers["seller_city"].value_counts().head(10))
sellers.info()
unmatched_order_sellers = order_items[
    ~order_items["seller_id"].isin(sellers["seller_id"])
]
print("Unmatched Seller IDs:",len(unmatched_order_sellers))

geolocation = pd.read_csv(RAW_DATA_DIR / "olist_geolocation_dataset.csv")
print("shape of geolocation:",geolocation.shape)
print("/n Frist 5 Rows")
print(geolocation.head())
print(geolocation.columns)
print("\n Missing value")
print(geolocation.isnull().sum())
print("percentage of missing value")
print((geolocation.isnull().sum()/len(geolocation))*100)
print("Total Duplicate Row:",geolocation.duplicated().sum())
duplicate_geolocation = geolocation[
    geolocation.duplicated(keep=False)
]
print("Total Duplicate Geolocation:",len(duplicate_geolocation))
print("Sample of Duplicate Records")
print(duplicate_geolocation.head(10))
print("Total Unique ZIP Prefixes:")
print(geolocation["geolocation_zip_code_prefix"].nunique())

print("\nMost Frequent ZIP Prefixes:")
print(geolocation["geolocation_zip_code_prefix"].value_counts().head(10))
geolocation.info()
print(geolocation[
    ["geolocation_lat","geolocation_lng"]
].describe())
outside_brazil = geolocation[
    (geolocation["geolocation_lat"] < -35) |
    (geolocation["geolocation_lat"] > 6) |
    (geolocation["geolocation_lng"] < -75) |
    (geolocation["geolocation_lng"] > -28)
]

print("Records Outside Approximate Brazil Bounds:", len(outside_brazil))

print("\nSample Records:")
print(outside_brazil.head(10))
print(outside_brazil.to_string(index=False))
unmatched_customer_locations = customers[
    ~customers["customer_zip_code_prefix"].isin(
        geolocation["geolocation_zip_code_prefix"]
    )
]

print("Unmatched Customer ZIP Prefix Records:",
      len(unmatched_customer_locations))
missing_customer_zips = unmatched_customer_locations["customer_zip_code_prefix"].unique()
print("Unique Missing Customer ZIP Prefixes:",
      len(missing_customer_zips))

print(missing_customer_zips)
print(
    unmatched_customer_locations[
        [
            "customer_zip_code_prefix",
            "customer_city",
            "customer_state"
        ]
    ].to_string(index=False)
)
print(
    unmatched_customer_locations["customer_state"]
    .value_counts()
)
unmatched_seller_locations = sellers[
    ~sellers["seller_zip_code_prefix"].isin(
        geolocation["geolocation_zip_code_prefix"]
    )
]

print("Unmatched Seller ZIP Prefix Records:",
      len(unmatched_seller_locations))
print(
    unmatched_seller_locations[
        [
            "seller_zip_code_prefix",
            "seller_city",
            "seller_state"
        ]
    ].to_string(index=False)
)
product_category_translation = pd.read_csv(
    RAW_DATA_DIR / "product_category_name_translation.csv"
)

print(product_category_translation.shape)
print(product_category_translation.head())
print("Missing Values:")
print(product_category_translation.isnull().sum())
print(
    "Duplicate Portuguese Categories:",
    product_category_translation["product_category_name"].duplicated().sum()
)

print(
    "Duplicate English Categories:",
    product_category_translation["product_category_name_english"].duplicated().sum()
)

print(
    "Duplicate Full Rows:",
    product_category_translation.duplicated().sum()
)
unmatched_product_categories = products[
    products["product_category_name"].notna() &
    ~products["product_category_name"].isin(
        product_category_translation["product_category_name"]
    )
]

print(
    "Unmatched Product Category Records:",
    len(unmatched_product_categories)
)

print(
    "\nUnmatched Unique Categories:"
)

print(
    unmatched_product_categories[
        "product_category_name"
    ].unique()
)
print("\n")
print(
    unmatched_product_categories[
        "product_category_name"
    ].value_counts()
)