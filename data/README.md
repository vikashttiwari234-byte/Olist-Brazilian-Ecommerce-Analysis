# Dataset Setup

Download the Olist Brazilian E-Commerce Public Dataset from:
https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce

Place the nine original CSV files in `data/row/` with their original filenames. Run `scripts/02_data_cleaning.py` to generate the cleaned CSVs in `data/row/cleaned/`.

The CSV files are excluded from Git using `.gitignore` because the geolocation dataset is large. Keep a local copy of the data files to run Python, MySQL, and Power BI workflows.
