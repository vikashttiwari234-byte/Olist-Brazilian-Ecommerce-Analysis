# Python Project Quality Assurance and Reproducibility

## Verification scope

The project workflow consists of three Python scripts, executed in sequence against the Olist dataset:

1. `scripts/01_data_understanding.py` — dataset profiling and initial data-quality investigation.
2. `scripts/02_data_cleaning.py` — standardization and cleaned dataset generation.
3. `scripts/03_exploratory_data_analysis.py` — business analysis and chart generation.

The verified Python workflow completed successfully. The EDA generated **32 PNG visualizations** in `visualizations/`. Script paths are resolved relative to the project directory so the repository can be moved between computers.

## Dataset validation baseline

| Dataset | Expected cleaned rows | Columns |
|---|---:|---:|
| Customers | 99,441 | 5 |
| Orders | 99,441 | 8 |
| Order Items | 112,650 | 7 |
| Order Payments | 103,886 | 5 |
| Order Reviews | 99,224 | 7 |
| Products | 32,951 | 9 |
| Sellers | 3,095 | 4 |
| Geolocation | 738,332 | 5 |
| Category Translation | 71 | 2 |

The documented relationship checks cover Orders-to-Customers, Order Items-to-Orders/Products/Sellers, and Payments/Reviews-to-Orders. The expected unmatched count for these validated relationships is zero.

## Headline metric reference

| Metric | Reference result |
|---|---:|
| Total orders | 99,441 |
| Delivered orders | 96,478 (97.02%) |
| Unique customer identities | 96,096 |
| Repeat customers | 2,997 (3.12%) |
| Total recorded payment value | R$16,008,872.12 |
| Total item sales value | R$13,591,643.70 |
| Peak order month | November 2017 (7,544 orders) |
| Peak monthly payment value | November 2017 (R$1,194,882.80) |

These are descriptive dataset measures. Payment value and item sales value are not profit measures.

## Repository and portability checks

- Python scripts use project-relative paths rather than machine-specific absolute paths.
- The 32 chart images are stored in `visualizations/`; selected images are embedded in the root README using relative links.
- CSV datasets are excluded from Git to keep the repository lightweight. Download the public dataset and follow `data/README.md` to recreate the local data folders.
- Dependencies are listed in `requirements.txt`.
- `.gitignore` excludes local data files, virtual environments, caches, and temporary files.

## Analytical safeguards

- Payment, order-item, and review tables have different grains; aggregate before combining facts to prevent inflated totals.
- Repeated source `review_id` values are retained as found in the source data.
- Delivery metrics use delivered orders with the required timestamps.
- Geolocation ZIP prefixes are not unique geographic keys.
- Seller/category review measures are order-associated observations and do not establish causation.
