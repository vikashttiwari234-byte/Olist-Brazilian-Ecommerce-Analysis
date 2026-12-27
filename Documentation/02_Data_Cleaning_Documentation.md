# Data Cleaning Documentation
## Olist Brazilian E-Commerce Data Analysis

## 1. Objective
The cleaning phase prepares the nine source CSV datasets for consistent analysis. The project preserves the original raw files and writes cleaned files to `data/row/cleaned/`.

## 2. Cleaning Principles
- Preserve source rows unless a documented cleaning rule applies.
- Do not replace unknown values with invented values.
- Convert identifiers and ZIP prefixes to suitable types.
- Convert date/time fields to datetime values.
- Remove only exact duplicate geolocation rows.
- Retain meaningful missing values and explain their impact on each analysis.
- Save cleaned datasets separately from raw datasets.

## 3. Dataset-wise Transformations

| Dataset | Transformation | Reason |
|---|---|---|
| Customers | `customer_zip_code_prefix` converted to string and padded to five characters with `zfill(5)` | ZIP prefixes are identifiers; leading zeros must be preserved. |
| Orders | Five order lifecycle timestamp columns converted with `pd.to_datetime(errors="coerce")` | Enables date arithmetic and consistent timestamp handling. |
| Order Items | `shipping_limit_date` converted to datetime | Enables date-based inspection and consistent types. |
| Order Payments | Loaded and inspected; no row-level transformation required | No missing values or exact duplicate rows were identified. |
| Order Reviews | `review_creation_date` and `review_answer_timestamp` converted to datetime | Enables review timeline and response-delay analysis. |
| Products | `product_id` retained as string; missing category/weight/dimensions inspected, not imputed | IDs are categorical keys; missing product attributes should not be fabricated. |
| Sellers | `seller_zip_code_prefix` converted to string and padded to five characters | Preserves leading zeros in ZIP prefixes. |
| Geolocation | ZIP prefix converted to five-character string; exact duplicate rows removed; approximate out-of-Brazil coordinates inspected | Standardizes join key and removes repeated identical location records without discarding unique coordinate records. |
| Category Translation | Loaded, inspected, and saved to cleaned folder | Maintains a consistent lookup table for English category labels. |

## 4. Important Data Quality Decisions

### Missing values
Missing timestamps are retained because their presence can be associated with order status and incomplete order lifecycle events. Product category, weight, and dimensions are not filled with fabricated values. Analyses requiring those attributes exclude the affected records and report the resulting sample size.

### Duplicate records
Exact duplicate geolocation rows are removed. Other tables are not deduplicated merely because an identifier repeats:
- Order items can contain multiple items per order.
- Payments can contain multiple payment records per order.
- Reviews can contain multiple records per order, and repeated review IDs occur in the source.

### ZIP prefixes
ZIP prefixes are stored as text, not numeric values. Numeric conversion can remove leading zeros and damage joins.

### Date conversion
`errors="coerce"` converts invalid date strings to `NaT`. Missing values after conversion are checked and retained for investigation.

## 5. Output
The script writes nine cleaned CSV files to `data/row/cleaned/`, retaining the original filenames.

## 6. Reproducibility
Run the scripts from any working directory; file paths are resolved relative to each script location:
1. `python scripts/01_data_understanding.py`
2. `python scripts/02_data_cleaning.py`
3. `python scripts/03_exploratory_data_analysis.py`

Install dependencies first using `pip install -r requirements.txt`.

## 7. Limitations
- This is a cleaning workflow, not a guarantee that every source field is error-free.
- Approximate geographic boundary checks are investigative flags, not proof that a record is invalid.
- Geolocation ZIP prefixes can map to multiple coordinate records.
- Missing product attributes remain missing and are excluded from analyses that require them.
