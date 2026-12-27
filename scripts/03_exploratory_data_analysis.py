# Olist Brazilian E-Commerce Data Analysis
# Phase 3: Exploratory Data Analysis (EDA)
import pandas as pd 
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
import re

PROJECT_ROOT = Path(__file__).resolve().parents[1]
CLEANED_DATA_DIR = PROJECT_ROOT / "data" / "row" / "cleaned"
VISUALIZATION_DIR = PROJECT_ROOT / "visualizations"
VISUALIZATION_DIR.mkdir(parents=True, exist_ok=True)

_chart_counter = 0

def save_and_show_chart():
    """Save the current Matplotlib figure as a PNG, display it, then close it."""
    global _chart_counter
    _chart_counter += 1
    figure = plt.gcf()
    chart_title = figure.axes[0].get_title() if figure.axes else ""
    safe_title = re.sub(r"[^a-z0-9]+", "_", chart_title.lower()).strip("_")
    if not safe_title:
        safe_title = "analysis_chart"
    filename = f"{_chart_counter:02d}_{safe_title}.png"
    figure.savefig(
        VISUALIZATION_DIR / filename,
        dpi=200,
        bbox_inches="tight"
    )
    plt.show()
    plt.close(figure)

# Load Cleaned Datasets

customers = pd.read_csv(
    CLEANED_DATA_DIR / "olist_customers_dataset.csv"
)

orders = pd.read_csv(
    CLEANED_DATA_DIR / "olist_orders_dataset.csv"
)

order_items = pd.read_csv(
    CLEANED_DATA_DIR / "olist_order_items_dataset.csv"
)

order_payments = pd.read_csv(
    CLEANED_DATA_DIR / "olist_order_payments_dataset.csv"
)

order_reviews = pd.read_csv(
    CLEANED_DATA_DIR / "olist_order_reviews_dataset.csv"
)

products = pd.read_csv(
    CLEANED_DATA_DIR / "olist_products_dataset.csv"
)

sellers = pd.read_csv(
    CLEANED_DATA_DIR / "olist_sellers_dataset.csv",
    dtype={"seller_zip_code_prefix": str}
)

geolocation = pd.read_csv(
    CLEANED_DATA_DIR / "olist_geolocation_dataset.csv",
    dtype={"geolocation_zip_code_prefix": str}
)

category_translation = pd.read_csv(
    CLEANED_DATA_DIR / "product_category_name_translation.csv"
)
# Verify Loaded Datasets

datasets = {
    "Customers": customers,
    "Orders": orders,
    "Order Items": order_items,
    "Order Payments": order_payments,
    "Order Reviews": order_reviews,
    "Products": products,
    "Sellers": sellers,
    "Geolocation": geolocation,
    "Category Translation": category_translation
}

print("\nDataset Loading Verification")

for name, dataset in datasets.items():
    print(f"{name}: {dataset.shape}")
# Dataset Structure Verification

for name, dataset in datasets.items():

    print(f"\n{'=' * 60}")
    print(f"{name} Dataset Information")
    print("=" * 60)

    dataset.info()
#Monthly Order Trend Analysis

orders["order_month"]=(
    pd.to_datetime(orders["order_purchase_timestamp"]).dt.to_period("M")
)
monthly_orders = (
    orders.groupby("order_month")["order_id"]
    .nunique()
    .reset_index(name="total_orders")

)
print("\nMonthly Order Trend:")
print(monthly_orders.to_string(index=False))
# Monthly Order Trend Visualization

plt.figure(figsize=(14, 6))

plt.plot(
    monthly_orders["order_month"].astype(str),
    monthly_orders["total_orders"],
    marker="o"
)

plt.title("Monthly Order Trend")
plt.xlabel("Month")
plt.ylabel("Total Orders")

plt.xticks(rotation=45)
plt.grid(True)

plt.tight_layout()
save_and_show_chart()

# Order Status Analysis
order_status_count = (
    orders.groupby("order_status")["order_id"]
    .nunique()
    .reset_index(name="total_orders")
)
print("\n Order Status Count")
print(order_status_count.to_string(index=False))
# Order Status Percentage

order_status_count["percentage"] = (
    order_status_count["total_orders"] / orders["order_id"].nunique()
) * 100

order_status_count["percentage"] = (
    order_status_count["percentage"].round(2)
)

print("\nOrder Status Percentage:")
print(order_status_count.to_string(index=False))
# Order Status Visualization

plt.figure(figsize=(12, 6))

sns.barplot(
        saturation=1,
    data=order_status_count,
    x="order_status",
    y="total_orders"
)

plt.title("Order Status Distribution")
plt.xlabel("Order Status")
plt.ylabel("Total Orders")

plt.xticks(rotation=45)
plt.tight_layout()
save_and_show_chart()
# Monthly Total Payment Value Analysis
payment_data = pd.merge(
    orders[["order_id","order_purchase_timestamp"]],
    order_payments[["order_id","payment_value"]],
    on ="order_id",
    how = "inner"
)
print("\n Payment Data:")
print(payment_data.head())
# Extract Purchase Month
payment_data["order_month"] = (
    pd.to_datetime(payment_data["order_purchase_timestamp"]).dt.to_period("M")
)
# Calculate Monthly Total Payment Value
monthly_payment_value = (
    payment_data.groupby("order_month")["payment_value"]
    .sum()
    .reset_index(name="total_payment_value")
)
monthly_payment_value["total_payment_value"]=monthly_payment_value["total_payment_value"].round(2)
print("\n Monthly Total Payment Value")
print(monthly_payment_value.to_string(index=False))
# Monthly Total Payment Value Visualization
plt.figure(figsize=(14,6))
plt.plot(
    monthly_payment_value["order_month"].astype(str),
    monthly_payment_value["total_payment_value"],
    marker = "o",
    color = "green",
    linewidth = 2
)
plt.title("Monthly Total Payment Value Trend")
plt.xlabel("Month")
plt.ylabel("Total Payment Value (R$)")
plt.xticks(rotation = 45)
plt.grid(True)
plt.tight_layout()
save_and_show_chart()
# Merge Order Items with Products
category_sales = pd.merge(
    order_items[["product_id","price"]],
    products[["product_id","product_category_name"]],
    on = "product_id",
    how= "left"
)
print("\nCategory Sales Data (First 10 Rows):")
print(category_sales.head(10).to_string(index=False))
# Merge Category Translation

category_sales = pd.merge(
    category_sales,
    category_translation,
    on="product_category_name",
    how="left"
)

print("\nColumns after translation merge:")
print(category_sales.columns.tolist())

print("\nTranslated Category Sales Data:")
print(category_sales.head(10).to_string(index=False))
print(
    "\n Missing English Category Translation Count",
    category_sales["product_category_name_english"].isna().sum()
)
print("\nUntranslated Categories:")
print(
    category_sales.loc[
        category_sales["product_category_name_english"].isna(),
        "product_category_name"
    ].value_counts()
)

print(
    "\n Missing  Original Category Count:",
    category_sales["product_category_name"].isna().sum()
)
missing_both_category_names = (
    category_sales["product_category_name"].isna()
    & category_sales["product_category_name_english"].isna()
).sum()

print(
    "\nRecords Missing Both Original and English Category Names:",
    missing_both_category_names
)

# Use English category names where available; otherwise retain the original name.
category_sales["category_name_for_analysis"] = (
    category_sales["product_category_name_english"]
    .fillna(category_sales["product_category_name"])
)

print(
    "\nRemaining Missing Category Count:",
    category_sales["category_name_for_analysis"].isna().sum()
)

category_sales_summary = (
    category_sales
    .dropna(subset=["category_name_for_analysis"])
    .groupby("category_name_for_analysis")["price"]
    .sum()
    .reset_index(name="total_sales")
)
category_sales_summary["total_sales"] = (
    category_sales_summary["total_sales"].round(2)
)
print("\nCategory-wise Sales Summary:")
print(category_sales_summary.to_string(index=False))
# Top 10 Product Categories by Sales

top_10_categories = (
    category_sales_summary
    .sort_values(by="total_sales",ascending=False)
    .head(10)
)
print("\n Top 10 Categories")
print(top_10_categories.to_string(index=False))
# Top 10 Product Categories Visualization

plt.figure(figsize=(12, 7))

sns.barplot(
        saturation=1,
    data=top_10_categories,
    x="total_sales",
    y="category_name_for_analysis"
)

plt.title("Top 10 Product Categories by Sales")
plt.xlabel("Total Sales (R$)")
plt.ylabel("Product Category")

plt.tight_layout()
save_and_show_chart()
# Customer Purchase Behaviour Analysis
customer_orders = pd.merge(
    orders[["customer_id","order_id"]],
    customers[["customer_id","customer_unique_id"]],
    on = "customer_id",
    how= "left"
)
print(customer_orders.head())
print("\n Shape",customer_orders.shape)
orders_per_customer = (
    customer_orders
    .groupby("customer_unique_id")["order_id"]
    .nunique()
    .reset_index(name="total_orders")
)
print("\nOrders Per Customer:")
print(orders_per_customer.head(10))

print("\nTotal Unique Customers:", orders_per_customer.shape[0])

orders_per_customer["customer_type"] = np.where(
    orders_per_customer["total_orders"] == 1,
    "One-time Customer",
    "Repeat Customer"
)

customer_type_summary = (
    orders_per_customer["customer_type"]
    .value_counts()
    .reset_index()
)

customer_type_summary.columns = [
    "customer_type",
    "total_customers"
]

customer_type_summary["percentage"] = (
    customer_type_summary["total_customers"]
    / orders_per_customer["customer_unique_id"].nunique()
) * 100

customer_type_summary["percentage"] = (
    customer_type_summary["percentage"].round(2)
)

print("\nCustomer Purchase Behaviour:")
print(customer_type_summary.to_string(index=False))

# Purchase Frequency Distribution

purchase_frequency = (
    orders_per_customer["total_orders"]
    .value_counts()
    .sort_index()
    .reset_index()
)

purchase_frequency.columns = [
    "number_of_orders",
    "total_customers"
]

purchase_frequency = purchase_frequency.sort_values(
    by="number_of_orders",
    ascending=True
)

print("\nPurchase Frequency Distribution:")
print(purchase_frequency.to_string(index=False))

plt.figure(figsize=(10,6))
sns.barplot(
        saturation=1,
    data=purchase_frequency,
    x = "number_of_orders",
    y = "total_customers"
)
plt.title("Customer Purchase Frequency Distribution")
plt.xlabel("Number of Orders")
plt.ylabel("Total Customers")
plt.tight_layout()
save_and_show_chart()

order_payment_summary = (
    order_payments
    .groupby("order_id")["payment_value"]
    .sum()
    .reset_index(name="order_total_payment")
)

print("\nOrder Payment Summary:")
print(order_payment_summary.head(10))

print("\nTotal Orders in Payment Summary:",
      order_payment_summary["order_id"].nunique())
customer_spending = pd.merge(
    customer_orders,
    order_payment_summary,
    on="order_id",
    how="inner"
)

customer_spending_summary = (
    customer_spending
    .groupby("customer_unique_id")
    .agg(
        total_spending=("order_total_payment", "sum"),
        paid_orders=("order_id", "nunique")
    )
    .reset_index()
)

customer_spending_summary["total_spending"] = (
    customer_spending_summary["total_spending"].round(2)
)

print("\nCustomer Spending Summary:")
print(customer_spending_summary.head(10))

print("\nTotal Customers:", 
      customer_spending_summary["customer_unique_id"].nunique())
# Customer Spending Statistics

spending_statistics = customer_spending_summary["total_spending"].describe()

print("\nCustomer Spending Statistics:")
print(spending_statistics)

print("\nAverage Spending:",
      round(customer_spending_summary["total_spending"].mean(), 2))

print("\nMedian Spending:",
      round(customer_spending_summary["total_spending"].median(), 2))

print("\nHighest Spending:",
      round(customer_spending_summary["total_spending"].max(), 2))

print("\nLowest Spending:",
      round(customer_spending_summary["total_spending"].min(), 2))
zero_spending_customers = customer_spending_summary[
    customer_spending_summary["total_spending"] == 0
]

print("\nZero-Spending Customers:")
print(zero_spending_customers)

print(
    "\nTotal Zero-Spending Customers:",
    zero_spending_customers.shape[0]
)
# Customer Spending Distribution

plt.figure(figsize=(10, 6))

sns.histplot(
        color="steelblue",
    data=customer_spending_summary,
    x="total_spending",
    bins=50,
    kde=True
)

plt.title("Customer Spending Distribution")
plt.xlabel("Total Customer Spending (R$)")
plt.ylabel("Number of Customers")

plt.tight_layout()
save_and_show_chart()
# Customer Spending Boxplot

plt.figure(figsize=(10, 5))

sns.boxplot(
    data=customer_spending_summary,
    x="total_spending"
)

plt.title("Customer Spending Boxplot")
plt.xlabel("Total Customer Spending (R$)")

plt.tight_layout()
save_and_show_chart()
# Customer Spending Outlier Analysis using IQR

Q1 = customer_spending_summary["total_spending"].quantile(0.25)

Q3 = customer_spending_summary["total_spending"].quantile(0.75)

IQR = Q3 - Q1

lower_bound = Q1 - (1.5 * IQR)

upper_bound = Q3 + (1.5 * IQR)

spending_outliers = customer_spending_summary[
    (customer_spending_summary["total_spending"] < lower_bound) |
    (customer_spending_summary["total_spending"] > upper_bound)
]

print("\nQ1:", round(Q1, 2))
print("Q3:", round(Q3, 2))
print("IQR:", round(IQR, 2))

print("\nLower Bound:", round(lower_bound, 2))
print("Upper Bound:", round(upper_bound, 2))

print("\nTotal Potential Outliers:", spending_outliers.shape[0])

print("\nTop 10 High-Spending Outliers:")
print(
    spending_outliers
    .sort_values(by="total_spending", ascending=False)
    .head(10)
    .to_string(index=False)
)
# High-Spending Customer Behaviour Analysis

customer_value_analysis = pd.merge(
    customer_spending_summary,
    orders_per_customer,
    on="customer_unique_id",
    how="inner"
)

customer_value_analysis["customer_segment"] = np.where(
    customer_value_analysis["total_spending"] > upper_bound,
    "High-Spending Customer",
    "Regular-Spending Customer"
)

customer_value_analysis["average_payment_per_paid_order"] = (
    customer_value_analysis["total_spending"]
    / customer_value_analysis["paid_orders"]
).round(2)

print("\nCustomer Value Analysis:")
print(customer_value_analysis.head(10))

print("\nTotal Customers:", customer_value_analysis.shape[0])
# Customer Segment Comparison

customer_segment_summary = (
    customer_value_analysis
    .groupby("customer_segment")
    .agg(
        total_customers=("customer_unique_id", "nunique"),
        average_spending=("total_spending", "mean"),
        median_spending=("total_spending", "median"),
        average_orders=("total_orders", "mean"),
        segment_total_spending=("total_spending", "sum"),
        total_paid_orders=("paid_orders", "sum")
    )
    .reset_index()
)

# Weighted segment-level average: total payment value / total paid orders.
customer_segment_summary["average_payment_per_order"] = (
    customer_segment_summary["segment_total_spending"]
    / customer_segment_summary["total_paid_orders"]
)

customer_segment_summary = customer_segment_summary.drop(
    columns=["segment_total_spending", "total_paid_orders"]
)

customer_segment_summary = customer_segment_summary.round(2)

print("\nCustomer Segment Comparison:")
print(customer_segment_summary.to_string(index=False))

customer_contribution = (
    customer_value_analysis
    .groupby("customer_segment")["total_spending"]
    .sum()
    .reset_index(name="segment_total_spending")
)

customer_contribution["contribution_percentage"] = (
    customer_contribution["segment_total_spending"]
    / customer_value_analysis["total_spending"].sum()
) * 100

customer_contribution["segment_total_spending"] = (
    customer_contribution["segment_total_spending"].round(2)
)

customer_contribution["contribution_percentage"] = (
    customer_contribution["contribution_percentage"].round(2)
)

print("\nCustomer Segment Contribution:")
print(customer_contribution.to_string(index=False))

plt.figure(figsize=(9, 5))

sns.barplot(
        saturation=1,
    data=customer_contribution,
    x="contribution_percentage",
    y="customer_segment"
)

plt.title("Customer Segment Contribution to Total Spending")
plt.xlabel("Contribution Percentage (%)")
plt.ylabel("Customer Segment")

plt.xlim(0, 100)

for index, value in enumerate(
    customer_contribution["contribution_percentage"]
):
    plt.text(value + 1, index, f"{value:.2f}%")

plt.tight_layout()
save_and_show_chart()
customer_state_summary = (
    customers
    .groupby("customer_state")["customer_unique_id"]
    .nunique()
    .reset_index(name="total_customers")
)

customer_state_summary = customer_state_summary.sort_values(
    by="total_customers",
    ascending=False
)

print("\nCustomer Distribution by State:")
print(customer_state_summary.to_string(index=False))

print("\nTop 10 States by Customers:")
print(customer_state_summary.head(10).to_string(index=False))

top_10_customer_states = customer_state_summary.head(10)

plt.figure(figsize=(10, 6))

sns.barplot(
        saturation=1,
    data=top_10_customer_states,
    x="total_customers",
    y="customer_state"
)

plt.title("Top 10 States by Customer Count")
plt.xlabel("Number of Unique Customers")
plt.ylabel("Customer State")

plt.tight_layout()
save_and_show_chart()
customer_order_states = pd.merge(
    customer_orders,
    customers[["customer_id", "customer_state"]],
    on="customer_id",
    how="left"
)

print("\nCustomer Order States:")
print(customer_order_states.head())

print("\nCustomer Order States Shape:")
print(customer_order_states.shape)

state_payment_data = pd.merge(
    customer_order_states,
    order_payment_summary,
    on="order_id",
    how="inner"
)

print("\nState Payment Data:")
print(state_payment_data.head())

print("\nState Payment Data Shape:")
print(state_payment_data.shape)
state_payment_summary = (
    state_payment_data
    .groupby("customer_state")["order_total_payment"]
    .sum()
    .reset_index(name="total_payment_value")
)

state_payment_summary["total_payment_value"] = (
    state_payment_summary["total_payment_value"].round(2)
)

state_payment_summary = state_payment_summary.sort_values(
    by="total_payment_value",
    ascending=False
)

print("\nState-wise Total Payment Value:")
print(state_payment_summary.to_string(index=False))

print("\nTop 10 States by Payment Value:")
print(state_payment_summary.head(10).to_string(index=False))
top_10_state_payments = state_payment_summary.head(10)

plt.figure(figsize=(10, 6))

sns.barplot(
        saturation=1,
    data=top_10_state_payments,
    x="total_payment_value",
    y="customer_state"
)

plt.title("Top 10 States by Total Payment Value")
plt.xlabel("Total Payment Value (R$)")
plt.ylabel("Customer State")

plt.tight_layout()
save_and_show_chart()

# Average Payment per Customer by State

state_customer_payment = pd.merge(
    state_payment_summary,
    customer_state_summary,
    on="customer_state",
    how="inner"
)

state_customer_payment["average_payment_per_customer"] = (
    state_customer_payment["total_payment_value"]
    / state_customer_payment["total_customers"]
)

state_customer_payment["average_payment_per_customer"] = (
    state_customer_payment["average_payment_per_customer"].round(2)
)

state_customer_payment = state_customer_payment.sort_values(
    by="average_payment_per_customer",
    ascending=False
)

print("\nAverage Payment per Customer by State:")
print(state_customer_payment.to_string(index=False))

print("\nTop 10 States by Average Payment per Customer:")
print(state_customer_payment.head(10).to_string(index=False))
# Top 10 States by Average Payment per Customer

top_10_states = state_customer_payment.head(10).sort_values(
    by="average_payment_per_customer",
    ascending=True
)

plt.figure(figsize=(10, 6))

sns.barplot(
        saturation=1,
    data=top_10_states,
    x="average_payment_per_customer",
    y="customer_state"
)

plt.title("Top 10 States by Average Payment per Customer")
plt.xlabel("Average Payment per Customer (R$)")
plt.ylabel("Customer State")

plt.tight_layout()
save_and_show_chart()


# Delivery Performance Analysis

# Step 1: Convert delivery date columns to datetime
date_columns = [
    "order_purchase_timestamp",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]

for col in date_columns:
    orders[col] = pd.to_datetime(orders[col], errors="coerce")


# Step 2: Select delivered orders AFTER date conversion
delivered_orders = orders[
    orders["order_status"] == "delivered"
].copy()


# Step 3: Count delivered orders with missing actual delivery date
missing_delivery_date = delivered_orders[
    delivered_orders["order_delivered_customer_date"].isna()
].shape[0]


# Step 4: Keep orders with all required dates
delivery_data = delivered_orders.dropna(
    subset=date_columns
).copy()


# Step 5: Calculate actual delivery time in days
delivery_data["delivery_time_days"] = (
    delivery_data["order_delivered_customer_date"]
    - delivery_data["order_purchase_timestamp"]
).dt.total_seconds() / 86400


# Step 6: Calculate delivery delay in days
delivery_data["delivery_delay_days"] = (
    delivery_data["order_delivered_customer_date"]
    - delivery_data["order_estimated_delivery_date"]
).dt.total_seconds() / 86400


# Step 7: Classify delivery performance
delivery_data["delivery_status"] = np.where(
    delivery_data["delivery_delay_days"] > 0,
    "Late",
    "On Time"
)


# Step 8: Overall delivery performance
print("\nDelivery Performance Summary:")

print("Total Delivered Orders:", len(delivered_orders))

print("Delivered Orders with Missing Required Dates:",
      len(delivered_orders) - len(delivery_data))

print("Orders Used for Analysis:", len(delivery_data))

print("Missing Actual Delivery Dates:", missing_delivery_date)

print("\nAverage Delivery Time (Days):",
      round(delivery_data["delivery_time_days"].mean(), 2))

print("Median Delivery Time (Days):",
      round(delivery_data["delivery_time_days"].median(), 2))


# Step 9: On-Time vs Late Delivery Summary
delivery_status_summary = (
    delivery_data["delivery_status"]
    .value_counts()
    .reset_index()
)

delivery_status_summary.columns = [
    "delivery_status",
    "total_orders"
]

delivery_status_summary["percentage"] = (
    delivery_status_summary["total_orders"]
    / len(delivery_data) * 100
).round(2)


print("\nOn-Time vs Late Delivery:")
print(delivery_status_summary.to_string(index=False))

# State-wise Delivery Performance Analysis

# Merge delivery data with customer state information
state_delivery_data = pd.merge(
    delivery_data,
    customers[["customer_id", "customer_state"]],
    on="customer_id",
    how="left"
)

# Calculate state-wise delivery performance
state_delivery_summary = (
    state_delivery_data
    .groupby("customer_state")
    .agg(
        total_delivered_orders=("order_id", "nunique"),
        average_delivery_time=("delivery_time_days", "mean"),
        late_delivered_orders=(
            "delivery_status",
            lambda x: (x == "Late").sum()
        )
    )
    .reset_index()
)

# Calculate late delivery percentage
state_delivery_summary["late_delivery_percentage"] = (
    state_delivery_summary["late_delivered_orders"]
    / state_delivery_summary["total_delivered_orders"] * 100
).round(2)

# Round average delivery time
state_delivery_summary["average_delivery_time"] = (
    state_delivery_summary["average_delivery_time"].round(2)
)

# Sort states by late delivery percentage
state_delivery_summary = state_delivery_summary.sort_values(
    by="late_delivery_percentage",
    ascending=False
)

print("\nState-wise Delivery Performance:")
print(state_delivery_summary.to_string(index=False))

print("\nTop 10 States by Late Delivery Percentage:")
print(state_delivery_summary.head(10).to_string(index=False))

# Top 10 States by Late Delivery Percentage

top_10_late_states = state_delivery_summary.head(10).sort_values(
    by="late_delivery_percentage",
    ascending=True
)

plt.figure(figsize=(10, 6))

sns.barplot(
        saturation=1,
    data=top_10_late_states,
    x="late_delivery_percentage",
    y="customer_state"
)

plt.title("Top 10 States by Late Delivery Percentage")
plt.xlabel("Late Delivery Percentage (%)")
plt.ylabel("Customer State")

plt.tight_layout()
save_and_show_chart()
# Review and Delivery Analysis - Validation
print("\nReview Data Join Validation:")
print("Total Review Records:",len(order_reviews))

print("Unique Order with Reviews:",
      order_reviews["order_id"].nunique())
print("\n missing orders ids:",
      order_reviews["order_id"].isna().sum())
print("Orders with Multiple Review Records:",
      (order_reviews.groupby("order_id").size() > 1).sum())

print("Maximum Reviews for a Single Order:",
      order_reviews.groupby("order_id").size().max())
# Create Order-level Review Summary

order_review_summary = (
    order_reviews
    .groupby("order_id")
    .agg(
        average_review_score=("review_score", "mean"),
        total_reviews=("review_score", "count")
    )
    .reset_index()
)

print("\nOrder-level Review Summary:")
print(order_review_summary.head())

print("\nTotal Orders in Review Summary:",
      order_review_summary["order_id"].nunique())

print("Total Review Summary Records:",
      len(order_review_summary))
# Merge Delivery Data with Review Summary

review_delivery_data = pd.merge(
    delivery_data[
        ["order_id", "delivery_status", "delivery_delay_days"]
    ],
    order_review_summary,
    on="order_id",
    how="inner"
)

print("\nReview vs Delivery Data:")
print(review_delivery_data.head())

print("\nTotal Records After Merge:",
      len(review_delivery_data))

print("Unique Orders After Merge:",
      review_delivery_data["order_id"].nunique())

print("\nDelivery Status Counts:")
print(review_delivery_data["delivery_status"].value_counts())

# Average Review Score by Delivery Status

review_score_comparison = (
    review_delivery_data
    .groupby("delivery_status")
    .agg(
        total_orders=("order_id", "nunique"),
        average_review_score=("average_review_score", "mean"),
        median_review_score=("average_review_score", "median")
    )
    .reset_index()
)

review_score_comparison[
    ["average_review_score", "median_review_score"]
] = review_score_comparison[
    ["average_review_score", "median_review_score"]
].round(2)

print("\nAverage Review Score by Delivery Status:")
print(review_score_comparison.to_string(index=False))
#  Review Score Distribution by Delivery Status

review_distribution = (
    review_delivery_data
    .groupby(["delivery_status", "average_review_score"])
    .size()
    .reset_index(name="total_reviews")
)

review_distribution["percentage"] = (
    review_distribution["total_reviews"]
    / review_distribution.groupby("delivery_status")["total_reviews"]
        .transform("sum") * 100
).round(2)

print("\nReview Score Distribution:")
print(review_distribution.to_string(index=False))
#  Categorize Customer Satisfaction

review_delivery_data["satisfaction_level"] = np.select(
    [
        review_delivery_data["average_review_score"] <= 2,
        review_delivery_data["average_review_score"] < 4
    ],
    [
        "Low Satisfaction",
        "Medium Satisfaction"
    ],
    default="High Satisfaction"
)

satisfaction_summary = (
    review_delivery_data
    .groupby(["delivery_status", "satisfaction_level"])
    .size()
    .reset_index(name="total_orders")
)

satisfaction_summary["percentage"] = (
    satisfaction_summary["total_orders"]
    / satisfaction_summary.groupby("delivery_status")["total_orders"]
        .transform("sum") * 100
).round(2)

print("\nCustomer Satisfaction by Delivery Status:")
print(satisfaction_summary.to_string(index=False))
#  Customer Satisfaction Visualization

satisfaction_pivot = satisfaction_summary.pivot(
    index="delivery_status",
    columns="satisfaction_level",
    values="percentage"
)

satisfaction_pivot = satisfaction_pivot[
    ["Low Satisfaction", "Medium Satisfaction", "High Satisfaction"]
]

satisfaction_pivot.plot(
    kind="bar",
    stacked=True,
    figsize=(10, 6)
)

plt.title("Customer Satisfaction by Delivery Status")
plt.xlabel("Delivery Status")
plt.ylabel("Percentage of Orders")
plt.xticks(rotation=0)
plt.legend(title="Satisfaction Level")
plt.tight_layout()
save_and_show_chart()
# Monthly Customer Review Trend

# Step 1: Convert Review Creation Date to Datetime
order_reviews["review_creation_date"] = pd.to_datetime(
    order_reviews["review_creation_date"],
    errors="coerce"
)

# Step 2: Create Review Month
order_reviews["review_month"] = (
    order_reviews["review_creation_date"].dt.to_period("M")
)

# Step 3: Calculate Monthly Review Summary
monthly_review_summary = (
    order_reviews
    .dropna(subset=["review_month", "review_score"])
    .groupby("review_month")
    .agg(
        total_reviews=("review_score", "count"),
        average_review_score=("review_score", "mean")
    )
    .reset_index()
)

# Step 4: Round Average Review Score
monthly_review_summary["average_review_score"] = (
    monthly_review_summary["average_review_score"].round(2)
)

# Step 5: Display Results
print("\nMonthly Customer Review Trend:")
print(monthly_review_summary.to_string(index=False))

print("\nTotal Months Analyzed:",
      monthly_review_summary["review_month"].nunique())

print("Total Reviews Analyzed:",
      monthly_review_summary["total_reviews"].sum())
# Monthly Customer Review Trend Visualization

plt.figure(figsize=(12, 6))

plt.plot(
    monthly_review_summary["review_month"].astype(str),
    monthly_review_summary["average_review_score"],
    marker="o",
    linewidth=2
)

plt.title("Monthly Average Customer Review Score")
plt.xlabel("Review Month")
plt.ylabel("Average Review Score")

plt.xticks(rotation=45)
plt.ylim(0, 5)
plt.grid(True, alpha=0.3)

plt.tight_layout()
save_and_show_chart()
# Product Category-wise Customer Satisfaction Analysis

# Step 1: Connect Order Items with Product Categories

order_category_data = pd.merge(
    order_items[["order_id", "product_id"]],
    products[["product_id", "product_category_name"]],
    on="product_id",
    how="left"
)

# Step 2: Add English Category Names
order_category_data = pd.merge(
    order_category_data,
    category_translation,
    on="product_category_name",
    how="left"
)

# Step 3: Use Original Category as Fallback
order_category_data["category_name_for_analysis"] = (
    order_category_data["product_category_name_english"]
    .fillna(order_category_data["product_category_name"])
)

# Step 4: Remove Records without Category Information
order_category_data = order_category_data.dropna(
    subset=["category_name_for_analysis"]
)

# Step 5: Keep Each Order-Category Combination Only Once
order_category_data = order_category_data[
    ["order_id", "category_name_for_analysis"]
].drop_duplicates()

# Step 6: Display Validation Results
print("\nOrder-wise Product Category Data:")
print(order_category_data.head())

print("\nTotal Order-Category Records:",
      len(order_category_data))

print("Unique Orders:",
      order_category_data["order_id"].nunique())

print("Unique Product Categories:",
      order_category_data["category_name_for_analysis"].nunique())

print("Duplicate Order-Category Combinations:",
      order_category_data.duplicated(
          subset=["order_id", "category_name_for_analysis"]
      ).sum())
# Merge Order Categories with Customer Reviews

category_review_data = pd.merge(
    order_category_data,
    order_review_summary,
    on="order_id",
    how="inner"
)

category_satisfaction_summary = (
    category_review_data
    .groupby("category_name_for_analysis")
    .agg(
        total_orders=("order_id", "nunique"),
        average_review_score=("average_review_score", "mean"),
        median_review_score=("average_review_score", "median")
    )
    .reset_index()
)

category_satisfaction_summary = (
    category_satisfaction_summary
    .sort_values("average_review_score", ascending=False)
)

category_satisfaction_summary[
    ["average_review_score", "median_review_score"]
] = category_satisfaction_summary[
    ["average_review_score", "median_review_score"]
].round(2)

print("\nCategory-wise Customer Satisfaction:")
print(category_satisfaction_summary.to_string(index=False))

# Category-wise Customer Satisfaction Chart

category_chart_data = (
    category_satisfaction_summary[
        category_satisfaction_summary["total_orders"] >= 100
    ]
    .sort_values("average_review_score", ascending=True)
)

plt.figure(figsize=(12, 14))

sns.barplot(
        saturation=1,
    data=category_chart_data,
    x="average_review_score",
    y="category_name_for_analysis"
)

plt.title("Category-wise Customer Satisfaction")
plt.xlabel("Average Review Score")
plt.ylabel("Product Category")
plt.xlim(0, 5)

plt.tight_layout()
save_and_show_chart()
# Seller-wise Sales Performance Analysis

seller_sales_summary = (
    order_items
    .groupby("seller_id")
    .agg(
        total_orders=("order_id", "nunique"),
        total_items_sold=("order_id", "count"),
        total_sales=("price", "sum"),
        average_item_price=("price", "mean")
    )
    .reset_index()
)

# Add Seller Location Information
seller_sales_summary = pd.merge(
    seller_sales_summary,
    sellers[["seller_id", "seller_city", "seller_state"]],
    on="seller_id",
    how="left"
)

# Calculate Sales Contribution
total_marketplace_sales = seller_sales_summary["total_sales"].sum()

seller_sales_summary["sales_contribution_pct"] = (
    seller_sales_summary["total_sales"]
    / total_marketplace_sales
) * 100

seller_sales_summary = seller_sales_summary.sort_values(
    "total_sales",
    ascending=False
)

seller_sales_summary[
    ["total_sales", "average_item_price", "sales_contribution_pct"]
] = seller_sales_summary[
    ["total_sales", "average_item_price", "sales_contribution_pct"]
].round(2)

print("\nTop 15 Sellers by Sales:")
print(seller_sales_summary.head(15).to_string(index=False))

print("\nTotal Sellers:", seller_sales_summary["seller_id"].nunique())

print("Total Marketplace Sales: R$",
      round(total_marketplace_sales, 2))
# Seller Sales Concentration Analysis

seller_concentration = seller_sales_summary.copy()

seller_concentration = seller_concentration.sort_values(
    "total_sales",
    ascending=False
).reset_index(drop=True)

seller_concentration["seller_rank"] = (
    seller_concentration.index + 1
)

seller_concentration["cumulative_sales"] = (
    seller_concentration["total_sales"].cumsum()
)

seller_concentration["cumulative_contribution_pct"] = (
    seller_concentration["cumulative_sales"]
    / total_marketplace_sales
) * 100

# Calculate contribution of top sellers
for n in [10, 50, 100]:
    contribution = seller_concentration.head(n)[
        "sales_contribution_pct"
    ].sum()

    print(f"Top {n} Sellers Contribution: {contribution:.2f}%")

# Number of sellers contributing to 80% of total sales
sellers_for_80_percent = (
    seller_concentration[
        seller_concentration["cumulative_contribution_pct"] >= 80
    ]["seller_rank"].min()
)

print("\nSellers Required for 80% of Total Sales:",
      sellers_for_80_percent)

print("\nCumulative Seller Contribution:")
print(
    seller_concentration[
        seller_concentration["seller_rank"].isin([10, 50, 100])
    ][
        ["seller_rank", "cumulative_contribution_pct"]
    ].to_string(index=False)
)
# Seller Sales Concentration - Pareto Chart

plt.figure(figsize=(12, 6))

plt.plot(
    seller_concentration["seller_rank"],
    seller_concentration["cumulative_contribution_pct"]
)

plt.axhline(
    y=80,
    linestyle="--",
    label="80% Sales Contribution"
)

plt.axvline(
    x=544,
    linestyle="--",
    label="544 Sellers"
)

plt.title("Seller Sales Concentration - Pareto Analysis")
plt.xlabel("Seller Rank")
plt.ylabel("Cumulative Sales Contribution (%)")
plt.xlim(1, 3095)
plt.ylim(0, 105)
plt.legend()
plt.grid(True)

plt.tight_layout()
save_and_show_chart()
# Seller-wise Customer Satisfaction Analysis

# Connect Orders with Sellers
seller_order_data = (
    order_items[["order_id", "seller_id"]]
    .drop_duplicates()
)

# Connect Seller Orders with Review Scores
seller_review_data = pd.merge(
    seller_order_data,
    order_review_summary,
    on="order_id",
    how="inner"
)

# Calculate Seller-wise Satisfaction
seller_satisfaction_summary = (
    seller_review_data
    .groupby("seller_id")
    .agg(
        total_orders=("order_id", "nunique"),
        average_review_score=("average_review_score", "mean"),
        median_review_score=("average_review_score", "median")
    )
    .reset_index()
)

# Add Seller Location
seller_satisfaction_summary = pd.merge(
    seller_satisfaction_summary,
    sellers[["seller_id", "seller_city", "seller_state"]],
    on="seller_id",
    how="left"
)

seller_satisfaction_summary[
    ["average_review_score", "median_review_score"]
] = seller_satisfaction_summary[
    ["average_review_score", "median_review_score"]
].round(2)

# Display Sellers with at Least 100 Reviewed Orders
reliable_seller_satisfaction = (
    seller_satisfaction_summary[
        seller_satisfaction_summary["total_orders"] >= 100
    ]
    .sort_values("average_review_score", ascending=False)
)

print("\nTop 15 Sellers by Customer Satisfaction:")
print(
    reliable_seller_satisfaction.head(15).to_string(index=False)
)

print("\nLowest 15 Sellers by Customer Satisfaction:")
print(
    reliable_seller_satisfaction.tail(15)
    .sort_values("average_review_score")
    .to_string(index=False)
)

print("\nTotal Sellers with Reviewed Orders:",
      seller_satisfaction_summary["seller_id"].nunique())

print("Sellers with at Least 100 Reviewed Orders:",
      len(reliable_seller_satisfaction))
# Top 10 and Bottom 10 Sellers - Satisfaction Comparison

top_10_sellers = (
    reliable_seller_satisfaction
    .nlargest(10, "average_review_score")
    .sort_values("average_review_score")
    .copy()
)

bottom_10_sellers = (
    reliable_seller_satisfaction
    .nsmallest(10, "average_review_score")
    .sort_values("average_review_score")
    .copy()
)

# Shorten Seller IDs for Readability
for data in [top_10_sellers, bottom_10_sellers]:
    data["seller_label"] = (
        data["seller_city"].str.title()
        + " ("
        + data["seller_id"].str[:6]
        + ")"
    )

# Top 10 Sellers Chart
plt.figure(figsize=(10, 6))

sns.barplot(
        saturation=1,
    data=top_10_sellers,
    x="average_review_score",
    y="seller_label"
)

plt.title("Top 10 Sellers - Customer Satisfaction")
plt.xlabel("Average Review Score")
plt.ylabel("Seller (City and ID)")
plt.xlim(0, 5)
plt.tight_layout()
save_and_show_chart()

# Bottom 10 Sellers Chart
plt.figure(figsize=(10, 6))

sns.barplot(
        saturation=1,
    data=bottom_10_sellers,
    x="average_review_score",
    y="seller_label"
)

plt.title("Bottom 10 Sellers - Customer Satisfaction")
plt.xlabel("Average Review Score")
plt.ylabel("Seller (City and ID)")
plt.xlim(0, 5)
plt.tight_layout()
save_and_show_chart()
# Seller-wise Delivery Performance Analysis

# Connect Sellers with Delivered Orders
seller_delivery_data = (
    order_items[["order_id", "seller_id"]]
    .drop_duplicates()
)

seller_delivery_data = pd.merge(
    seller_delivery_data,
    delivery_data[
        ["order_id", "delivery_time_days", "delivery_status"]
    ],
    on="order_id",
    how="inner"
)

# Calculate Seller-wise Delivery Performance
seller_delivery_summary = (
    seller_delivery_data
    .groupby("seller_id")
    .agg(
        total_delivered_orders=("order_id", "nunique"),
        average_delivery_time=("delivery_time_days", "mean"),
        late_delivered_orders=(
            "delivery_status",
            lambda x: (x == "Late").sum()
        )
    )
    .reset_index()
)

seller_delivery_summary["late_delivery_percentage"] = (
    seller_delivery_summary["late_delivered_orders"]
    / seller_delivery_summary["total_delivered_orders"]
) * 100

# Add Seller Location
seller_delivery_summary = pd.merge(
    seller_delivery_summary,
    sellers[["seller_id", "seller_city", "seller_state"]],
    on="seller_id",
    how="left"
)

seller_delivery_summary[
    ["average_delivery_time", "late_delivery_percentage"]
] = seller_delivery_summary[
    ["average_delivery_time", "late_delivery_percentage"]
].round(2)

# Keep Sellers with at Least 100 Delivered Orders
reliable_seller_delivery = seller_delivery_summary[
    seller_delivery_summary["total_delivered_orders"] >= 100
].copy()

# Sort by Late Delivery Percentage
reliable_seller_delivery = reliable_seller_delivery.sort_values(
    "late_delivery_percentage",
    ascending=False
)

print("\nTop 15 Sellers by Late Delivery Percentage:")
print(reliable_seller_delivery.head(15).to_string(index=False))

print("\nBottom 15 Sellers by Late Delivery Percentage:")
print(
    reliable_seller_delivery.tail(15)
    .sort_values("late_delivery_percentage")
    .to_string(index=False)
)

print("\nTotal Sellers with Delivered Orders:",
      seller_delivery_summary["seller_id"].nunique())

print("Sellers with at Least 100 Delivered Orders:",
      len(reliable_seller_delivery))
# Top 10 and Bottom 10 Sellers - Delivery Performance

top_10_late_sellers = (
    reliable_seller_delivery
    .nlargest(10, "late_delivery_percentage")
    .sort_values("late_delivery_percentage")
    .copy()
)

bottom_10_late_sellers = (
    reliable_seller_delivery
    .nsmallest(10, "late_delivery_percentage")
    .sort_values("late_delivery_percentage", ascending=False)
    .copy()
)

for data in [top_10_late_sellers, bottom_10_late_sellers]:
    data["seller_label"] = (
        data["seller_city"].str.title()
        + " ("
        + data["seller_id"].str[:6]
        + ")"
    )

# Highest Late Delivery Percentage
plt.figure(figsize=(10, 6))

sns.barplot(
        saturation=1,
    data=top_10_late_sellers,
    x="late_delivery_percentage",
    y="seller_label"
)

plt.title("Top 10 Sellers by Late Delivery Percentage")
plt.xlabel("Late Delivery Percentage (%)")
plt.ylabel("Seller (City and ID)")
plt.tight_layout()
save_and_show_chart()

# Lowest Late Delivery Percentage
plt.figure(figsize=(10, 6))

sns.barplot(
        saturation=1,
    data=bottom_10_late_sellers,
    x="late_delivery_percentage",
    y="seller_label"
)

plt.title("Top 10 Sellers with Lowest Late Delivery Percentage")
plt.xlabel("Late Delivery Percentage (%)")
plt.ylabel("Seller (City and ID)")
plt.tight_layout()
save_and_show_chart()
# Order Basket Size vs Order Value & Freight Cost Analysis

order_basket_summary = (
    order_items
    .groupby("order_id")
    .agg(
        total_items=("order_item_id", "count"),
        total_item_value=("price", "sum"),
        total_freight_cost=("freight_value", "sum")
    )
    .reset_index()
)

# Group orders according to basket size
order_basket_summary["basket_size"] = pd.cut(
    order_basket_summary["total_items"],
    bins=[0, 1, 2, 5, np.inf],
    labels=["1 Item", "2 Items", "3-5 Items", "6+ Items"]
)

# Compare order value and freight cost across basket sizes
basket_size_analysis = (
    order_basket_summary
    .groupby("basket_size", observed=True)
    .agg(
        total_orders=("order_id", "nunique"),
        average_items=("total_items", "mean"),
        average_order_value=("total_item_value", "mean"),
        median_order_value=("total_item_value", "median"),
        average_freight_cost=("total_freight_cost", "mean")
    )
    .reset_index()
)

basket_size_analysis["freight_to_item_value_pct"] = (
    basket_size_analysis["average_freight_cost"]
    / basket_size_analysis["average_order_value"]
    * 100
)

basket_size_analysis = basket_size_analysis.round(2)

print("\nOrder Basket Size vs Order Value & Freight Cost:")
print(basket_size_analysis.to_string(index=False))
# Visualizing Average Order Value vs Freight Cost by Basket Size

basket_chart_data = basket_size_analysis.set_index("basket_size")[
    ["average_order_value", "average_freight_cost"]
]

basket_chart_data.plot(
    kind="bar",
    figsize=(10, 6),
    width=0.75
)

plt.title("Average Order Value vs Freight Cost by Basket Size")
plt.xlabel("Order Basket Size")
plt.ylabel("Average Amount (R$)")
plt.xticks(rotation=0)
plt.legend(["Average Order Value", "Average Freight Cost"])
plt.tight_layout()
save_and_show_chart()
# Payment Installments vs Order Payment Value Analysis

order_installment_summary = (
    order_payments
    .groupby("order_id")
    .agg(
        payment_record_count=("payment_value", "count"),
        total_payment_value=("payment_value", "sum"),
        payment_installments=("payment_installments", "max")
    )
    .reset_index()
)

# Keep orders having only one payment record
single_payment_orders = order_installment_summary[
    order_installment_summary["payment_record_count"] == 1
].copy()

# Exclude missing or zero installment values
valid_installment_orders = single_payment_orders[
    single_payment_orders["payment_installments"] > 0
].copy()

# Create installment groups
valid_installment_orders["installment_group"] = pd.cut(
    valid_installment_orders["payment_installments"],
    bins=[0, 1, 2, 4, 6, 10, np.inf],
    labels=["1 Installment", "2 Installments", "3-4 Installments",
            "5-6 Installments", "7-10 Installments", "11+ Installments"]
)

# Compare payment value across installment groups
installment_analysis = (
    valid_installment_orders
    .groupby("installment_group", observed=True)
    .agg(
        total_orders=("order_id", "nunique"),
        average_payment_value=("total_payment_value", "mean"),
        median_payment_value=("total_payment_value", "median"),
        average_installments=("payment_installments", "mean")
    )
    .reset_index()
)

installment_analysis = installment_analysis.round(2)

print("\nPayment Installments vs Order Payment Value:")
print(installment_analysis.to_string(index=False))

print("\nAdditional Validation:")
print("Total Orders:", order_installment_summary["order_id"].nunique())
print("Orders with Single Payment Record:", len(single_payment_orders))
print("Orders Used in Analysis:", len(valid_installment_orders))
print(
    "Orders Excluded Due to Multiple Payment Records:",
    (order_installment_summary["payment_record_count"] > 1).sum()
)
# Payment Installments vs Average Payment Value

plt.figure(figsize=(10, 6))

sns.barplot(
        saturation=1,
    data=installment_analysis,
    x="installment_group",
    y="average_payment_value"
)

plt.title("Average Order Payment Value by Installment Group")
plt.xlabel("Payment Installment Group")
plt.ylabel("Average Payment Value (R$)")
plt.xticks(rotation=30)
plt.tight_layout()
save_and_show_chart()
# Product Weight vs Freight Cost Analysis

product_freight_data = order_items.merge(
    products[["product_id", "product_weight_g"]],
    on="product_id",
    how="left",
    validate="many_to_one"
)

# Keep records with valid product weights
valid_product_freight = product_freight_data[
    product_freight_data["product_weight_g"].notna()
    & (product_freight_data["product_weight_g"] > 0)
].copy()

# Classify products according to weight
valid_product_freight["weight_category"] = pd.cut(
    valid_product_freight["product_weight_g"],
    bins=[0, 500, 1000, 5000, 10000, np.inf],
    labels=["Under 500g", "500g-1kg", "1-5kg", "5-10kg", "10kg+"]
)

# Compare freight cost across product weight categories
weight_freight_analysis = (
    valid_product_freight
    .groupby("weight_category", observed=True)
    .agg(
        total_order_items=("order_item_id", "count"),
        average_product_weight_g=("product_weight_g", "mean"),
        average_freight_cost=("freight_value", "mean"),
        median_freight_cost=("freight_value", "median")
    )
    .reset_index()
)

weight_freight_analysis = weight_freight_analysis.round(2)

print("\nProduct Weight vs Freight Cost Analysis:")
print(weight_freight_analysis.to_string(index=False))

print("\nAdditional Validation:")
print("Total Order Items:", len(order_items))
print("Total Matched Product Records:", len(product_freight_data))
print(
    "Records with Missing Product Weight:",
    product_freight_data["product_weight_g"].isna().sum()
)
print(
    "Records with Zero or Negative Weight:",
    (
        product_freight_data["product_weight_g"].notna()
        & (product_freight_data["product_weight_g"] <= 0)
    ).sum()
)
print("Valid Records Used:", len(valid_product_freight))
# Product Weight vs Average Freight Cost

plt.figure(figsize=(10, 6))

sns.barplot(
        saturation=1,
    data=weight_freight_analysis,
    x="weight_category",
    y="average_freight_cost"
)

plt.title("Average Freight Cost by Product Weight Category")
plt.xlabel("Product Weight Category")
plt.ylabel("Average Freight Cost (R$)")
plt.xticks(rotation=20)
plt.tight_layout()
save_and_show_chart()
# Product Dimensions vs Freight Cost Analysis

product_dimension_data = order_items.merge(
    products[
        [
            "product_id",
            "product_length_cm",
            "product_height_cm",
            "product_width_cm"
        ]
    ],
    on="product_id",
    how="left",
    validate="many_to_one"
)

# Calculate product volume in cubic centimeters
product_dimension_data["product_volume_cm3"] = (
    product_dimension_data["product_length_cm"]
    * product_dimension_data["product_height_cm"]
    * product_dimension_data["product_width_cm"]
)

# Keep records with valid dimensions
valid_dimension_data = product_dimension_data[
    product_dimension_data[
        ["product_length_cm", "product_height_cm", "product_width_cm"]
    ].notna().all(axis=1)
    & (product_dimension_data["product_length_cm"] > 0)
    & (product_dimension_data["product_height_cm"] > 0)
    & (product_dimension_data["product_width_cm"] > 0)
].copy()

# Classify products according to volume
valid_dimension_data["volume_category"] = pd.cut(
    valid_dimension_data["product_volume_cm3"],
    bins=[0, 1000, 5000, 10000, 50000, np.inf],
    labels=[
        "Under 1,000 cm3",
        "1,000-5,000 cm3",
        "5,000-10,000 cm3",
        "10,000-50,000 cm3",
        "50,000+ cm3"
    ]
)

# Compare freight cost across volume categories
dimension_freight_analysis = (
    valid_dimension_data
    .groupby("volume_category", observed=True)
    .agg(
        total_order_items=("order_item_id", "count"),
        average_product_volume=("product_volume_cm3", "mean"),
        average_freight_cost=("freight_value", "mean"),
        median_freight_cost=("freight_value", "median")
    )
    .reset_index()
)

dimension_freight_analysis = dimension_freight_analysis.round(2)

print("\nProduct Dimensions vs Freight Cost Analysis:")
print(dimension_freight_analysis.to_string(index=False))

print("\nAdditional Validation:")
print("Total Order Items:", len(order_items))
print("Total Matched Product Records:", len(product_dimension_data))

print(
    "Records with Missing Dimensions:",
    product_dimension_data[
        ["product_length_cm", "product_height_cm", "product_width_cm"]
    ].isna().any(axis=1).sum()
)

print(
    "Records with Zero or Negative Dimensions:",
    (
        (product_dimension_data["product_length_cm"] <= 0)
        | (product_dimension_data["product_height_cm"] <= 0)
        | (product_dimension_data["product_width_cm"] <= 0)
    ).sum()
)

print("Valid Records Used:", len(valid_dimension_data))
# Product Volume vs Average Freight Cost

plt.figure(figsize=(11, 6))

sns.barplot(
        saturation=1,
    data=dimension_freight_analysis,
    x="volume_category",
    y="average_freight_cost"
)

plt.title("Average Freight Cost by Product Volume Category")
plt.xlabel("Product Volume Category (cm³)")
plt.ylabel("Average Freight Cost (R$)")
plt.xticks(rotation=20)
plt.tight_layout()
save_and_show_chart()
# Payment Type vs Order Payment Value Analysis

# Aggregate payment amount for each order and payment type
order_payment_type = (
    order_payments
    .groupby(["order_id", "payment_type"], as_index=False)
    .agg(
        payment_value=("payment_value", "sum")
    )
)

# Compare payment value across different payment types
payment_type_analysis = (
    order_payment_type
    .groupby("payment_type")
    .agg(
        total_orders=("order_id", "nunique"),
        average_payment_value=("payment_value", "mean"),
        median_payment_value=("payment_value", "median"),
        total_payment_value=("payment_value", "sum")
    )
    .reset_index()
    .sort_values("average_payment_value", ascending=False)
)

# Round monetary values for readability
payment_type_analysis[
    ["average_payment_value", "median_payment_value", "total_payment_value"]
] = payment_type_analysis[
    ["average_payment_value", "median_payment_value", "total_payment_value"]
].round(2)

print("\nPayment Type vs Order Payment Value:")
print(payment_type_analysis.to_string(index=False))
# Payment Type vs Average Payment Value

payment_chart_data = payment_type_analysis[
    payment_type_analysis["payment_type"] != "not_defined"
].copy()

plt.figure(figsize=(10, 6))

sns.barplot(
        saturation=1,
    data=payment_chart_data,
    x="average_payment_value",
    y="payment_type"
)

plt.title("Average Payment Value by Payment Type")
plt.xlabel("Average Payment Value (R$)")
plt.ylabel("Payment Type")
plt.tight_layout()
save_and_show_chart()
# Payment Type vs Customer Satisfaction Analysis

# Get average review score for each order
order_review_summary = (
    order_reviews
    .groupby("order_id", as_index=False)
    .agg(
        average_review_score=("review_score", "mean")
    )
)

# Get payment types used in each order
order_payment_types = order_payments[
    ["order_id", "payment_type"]
].drop_duplicates()

# Merge payment types with order reviews
payment_review_data = order_payment_types.merge(
    order_review_summary,
    on="order_id",
    how="inner"
)

# Compare customer satisfaction across payment types
payment_satisfaction_analysis = (
    payment_review_data
    .groupby("payment_type")
    .agg(
        total_orders=("order_id", "nunique"),
        average_review_score=("average_review_score", "mean"),
        median_review_score=("average_review_score", "median")
    )
    .reset_index()
    .sort_values("average_review_score", ascending=False)
)

payment_satisfaction_analysis[
    ["average_review_score", "median_review_score"]
] = payment_satisfaction_analysis[
    ["average_review_score", "median_review_score"]
].round(2)

print("\nPayment Type vs Customer Satisfaction:")
print(payment_satisfaction_analysis.to_string(index=False))
# Payment Type vs Average Customer Satisfaction

payment_satisfaction_chart = payment_satisfaction_analysis[
    payment_satisfaction_analysis["payment_type"] != "not_defined"
].copy()

plt.figure(figsize=(10, 6))

sns.barplot(
        saturation=1,
    data=payment_satisfaction_chart,
    x="average_review_score",
    y="payment_type"
)

plt.title("Average Customer Review Score by Payment Type")
plt.xlabel("Average Review Score")
plt.ylabel("Payment Type")
plt.xlim(0, 5)
plt.tight_layout()
save_and_show_chart()
# Product Category vs Delivery Performance Analysis

# Merge order items with product categories
category_delivery_data = order_items[
    ["order_id", "product_id"]
].merge(
    products[["product_id", "product_category_name"]],
    on="product_id",
    how="left",
    validate="many_to_one"
)

# Add English category names
category_delivery_data = category_delivery_data.merge(
    category_translation,
    on="product_category_name",
    how="left",
    validate="many_to_one"
)

# Use original category name where English translation is missing
category_delivery_data["category_name_for_analysis"] = (
    category_delivery_data["product_category_name_english"]
    .fillna(category_delivery_data["product_category_name"])
)

# Keep unique order-category combinations
category_delivery_data = (
    category_delivery_data
    .dropna(subset=["category_name_for_analysis"])
    [["order_id", "category_name_for_analysis"]]
    .drop_duplicates()
)

# Merge with delivery performance data
category_delivery_data = category_delivery_data.merge(
    delivery_data[
        ["order_id", "delivery_time_days", "delivery_status"]
    ],
    on="order_id",
    how="inner",
    validate="many_to_one"
)

# Calculate category-wise delivery performance
category_delivery_analysis = (
    category_delivery_data
    .groupby("category_name_for_analysis")
    .agg(
        total_orders=("order_id", "nunique"),
        average_delivery_time=("delivery_time_days", "mean"),
        median_delivery_time=("delivery_time_days", "median"),
        late_delivered_orders=(
            "delivery_status",
            lambda x: (x == "Late").sum()
        )
    )
    .reset_index()
)

# Calculate late delivery percentage
category_delivery_analysis["late_delivery_percentage"] = (
    category_delivery_analysis["late_delivered_orders"]
    / category_delivery_analysis["total_orders"] * 100
)

# Sort by late delivery percentage
category_delivery_analysis = (
    category_delivery_analysis
    .sort_values("late_delivery_percentage", ascending=False)
)

# Round numerical values
numeric_columns = [
    "average_delivery_time",
    "median_delivery_time",
    "late_delivery_percentage"
]

category_delivery_analysis[numeric_columns] = (
    category_delivery_analysis[numeric_columns].round(2)
)

print("\nProduct Category vs Delivery Performance:")
print(category_delivery_analysis.to_string(index=False))
# Product Category vs Late Delivery Percentage

category_delivery_chart = category_delivery_analysis[
    category_delivery_analysis["total_orders"] >= 100
].copy()

category_delivery_chart = category_delivery_chart.sort_values(
    "late_delivery_percentage",
    ascending=False
).head(15)

plt.figure(figsize=(12, 7))

sns.barplot(
        saturation=1,
    data=category_delivery_chart,
    x="late_delivery_percentage",
    y="category_name_for_analysis"
)

plt.title("Top 15 Product Categories by Late Delivery Percentage")
plt.xlabel("Late Delivery Percentage (%)")
plt.ylabel("Product Category")
plt.tight_layout()
save_and_show_chart()
# State-wise Order Cancellation Analysis

# Merge orders with customer state
state_order_data = orders[
    ["order_id", "customer_id", "order_status"]
].merge(
    customers[["customer_id", "customer_state"]],
    on="customer_id",
    how="left",
    validate="many_to_one"
)

# Calculate state-wise order and cancellation counts
state_cancellation_analysis = (
    state_order_data
    .groupby("customer_state")
    .agg(
        total_orders=("order_id", "nunique"),
        canceled_orders=(
            "order_status",
            lambda x: (x == "canceled").sum()
        )
    )
    .reset_index()
)

# Calculate cancellation percentage
state_cancellation_analysis["cancellation_percentage"] = (
    state_cancellation_analysis["canceled_orders"]
    / state_cancellation_analysis["total_orders"] * 100
)

# Sort by cancellation percentage
state_cancellation_analysis = (
    state_cancellation_analysis
    .sort_values("cancellation_percentage", ascending=False)
)

# Round percentage
state_cancellation_analysis["cancellation_percentage"] = (
    state_cancellation_analysis["cancellation_percentage"].round(2)
)

print("\nState-wise Order Cancellation Analysis:")
print(state_cancellation_analysis.to_string(index=False))
# State-wise Order Cancellation Percentage Chart

plt.figure(figsize=(12, 8))

sns.barplot(
        saturation=1,
    data=state_cancellation_analysis,
    x="cancellation_percentage",
    y="customer_state",
    color="steelblue"
)

plt.title("State-wise Order Cancellation Percentage")
plt.xlabel("Cancellation Percentage (%)")
plt.ylabel("Customer State")

plt.tight_layout()
save_and_show_chart()
# Day-wise Order Trend Analysis

# Extract day name from order purchase timestamp
orders["purchase_day"] = (
    orders["order_purchase_timestamp"].dt.day_name()
)

# Define weekday order
weekday_order = [
    "Monday", "Tuesday", "Wednesday",
    "Thursday", "Friday", "Saturday", "Sunday"
]

# Calculate total orders by weekday
day_wise_orders = (
    orders.groupby("purchase_day")
    .agg(total_orders=("order_id", "nunique"))
    .reindex(weekday_order)
    .reset_index()
)

print("\nDay-wise Order Trend:")
print(day_wise_orders.to_string(index=False))
# Day-wise Order Trend Visualization

plt.figure(figsize=(10, 6))

sns.barplot(
        saturation=1,
    data=day_wise_orders,
    x="purchase_day",
    y="total_orders",
    color="steelblue"
)

plt.title("Day-wise Order Trend")
plt.xlabel("Day of Week")
plt.ylabel("Total Orders")
plt.xticks(rotation=45)

plt.tight_layout()
save_and_show_chart()
# Hour-wise Order Trend Analysis

# Extract hour from order purchase timestamp
orders["purchase_hour"] = (
    orders["order_purchase_timestamp"].dt.hour
)

# Calculate total orders by hour
hour_wise_orders = (
    orders.groupby("purchase_hour")
    .agg(total_orders=("order_id", "nunique"))
    .reindex(range(24), fill_value=0)
    .reset_index()
)

print("\nHour-wise Order Trend:")
print(hour_wise_orders.to_string(index=False))
# Hour-wise Order Trend Visualization

plt.figure(figsize=(12, 6))

sns.lineplot(
    data=hour_wise_orders,
    x="purchase_hour",
    y="total_orders",
    marker="o"
)

plt.title("Hour-wise Order Trend")
plt.xlabel("Hour of Day")
plt.ylabel("Total Orders")

plt.xticks(range(24))
plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()
save_and_show_chart()
# Order Processing Time Analysis

# Select required columns
processing_data = orders[
    [
        "order_id",
        "order_approved_at",
        "order_delivered_carrier_date"
    ]
].copy()

# Convert timestamp columns into datetime format
processing_data["order_approved_at"] = pd.to_datetime(
    processing_data["order_approved_at"],
    errors="coerce"
)

processing_data["order_delivered_carrier_date"] = pd.to_datetime(
    processing_data["order_delivered_carrier_date"],
    errors="coerce"
)

# Remove records with missing timestamps
processing_data = processing_data.dropna(
    subset=[
        "order_approved_at",
        "order_delivered_carrier_date"
    ]
).copy()

# Calculate processing time in hours
processing_data["processing_time_hours"] = (
    processing_data["order_delivered_carrier_date"]
    - processing_data["order_approved_at"]
).dt.total_seconds() / 3600

# Remove negative processing times
processing_data = processing_data[
    processing_data["processing_time_hours"] >= 0
].copy()

# Calculate processing time statistics
processing_summary = processing_data["processing_time_hours"].agg(
    ["count", "mean", "median", "min", "max"]
)

print("\nOrder Processing Time Summary:")
print(processing_summary.round(2))

# Detailed statistical distribution
print("\nProcessing Time Distribution:")
print(processing_data["processing_time_hours"].describe().round(2))
plt.figure(figsize=(12, 6))

sns.histplot(
        color="steelblue",
    data=processing_data,
    x="processing_time_hours",
    bins=50,
    kde=True
)

plt.title("Distribution of Order Processing Time")
plt.xlabel("Processing Time (Hours)")
plt.ylabel("Number of Orders")

plt.tight_layout()
save_and_show_chart()
# Review Submission Delay Analysis

# Merge reviews with order delivery dates
review_delay_data = order_reviews[
    ["order_id", "review_id", "review_answer_timestamp"]
].merge(
    orders[
        ["order_id", "order_delivered_customer_date"]
    ],
    on="order_id",
    how="inner",
    validate="many_to_one"
)

# Convert timestamp columns into datetime format
date_columns = [
    "review_answer_timestamp",
    "order_delivered_customer_date"
]

for col in date_columns:
    review_delay_data[col] = pd.to_datetime(
        review_delay_data[col],
        errors="coerce"
    )

# Remove records with missing timestamps
review_delay_data = review_delay_data.dropna(
    subset=date_columns
).copy()

# Calculate review submission delay in days
review_delay_data["review_delay_days"] = (
    review_delay_data["review_answer_timestamp"]
    - review_delay_data["order_delivered_customer_date"]
).dt.total_seconds() / 86400

# Investigate negative review delays
negative_delay_data = review_delay_data[
    review_delay_data["review_delay_days"] < 0
].copy()

print("\nNegative Review Delay Count:")
print(negative_delay_data.shape[0])

print("\nNegative Review Delay Samples:")
print(
    negative_delay_data[
        [
            "order_id",
            "order_delivered_customer_date",
            "review_answer_timestamp",
            "review_delay_days"
        ]
    ].head(10).to_string(index=False)
)

# Investigate unusually high review delays
print("\nTop 10 Highest Review Delays:")

print(
    review_delay_data.sort_values(
        "review_delay_days",
        ascending=False
    )[
        [
            "order_id",
            "order_delivered_customer_date",
            "review_answer_timestamp",
            "review_delay_days"
        ]
    ].head(10).to_string(index=False)
)

# Keep valid non-negative review delays
valid_review_delay_data = review_delay_data[
    review_delay_data["review_delay_days"] >= 0
].copy()

# Calculate review submission delay statistics
review_delay_summary = valid_review_delay_data[
    "review_delay_days"
].agg(
    ["count", "mean", "median", "min", "max"]
)

print("\nReview Submission Delay Summary:")
print(review_delay_summary.round(2))

# Detailed statistical distribution
print("\nReview Submission Delay Distribution:")
print(
    valid_review_delay_data["review_delay_days"]
    .describe()
    .round(2)
)
# Identify reviews submitted after 30 days
reviews_after_30_days = valid_review_delay_data[
    valid_review_delay_data["review_delay_days"] > 30
]

print("\nReviews Submitted After 30 Days:")
print(reviews_after_30_days.shape[0])

print("\nPercentage of Reviews Submitted After 30 Days:")
print(
    round(
        len(reviews_after_30_days)
        / len(valid_review_delay_data) * 100,
        2
    ),
    "%"
)

# Prepare data for focused visualization (0-30 days)
review_delay_chart_data = valid_review_delay_data[
    valid_review_delay_data["review_delay_days"] <= 30
]

# Plot review submission delay distribution
plt.figure(figsize=(10, 5))

sns.histplot(
        color="steelblue",
    data=review_delay_chart_data,
    x="review_delay_days",
    bins=30,
    kde=True
)

plt.xlim(0, 30)
plt.title("Review Submission Delay Distribution (0–30 Days)")
plt.xlabel("Days Between Delivery and Review Submission")
plt.ylabel("Number of Reviews")
plt.tight_layout()
save_and_show_chart()
