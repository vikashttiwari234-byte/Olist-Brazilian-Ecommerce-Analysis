# GitHub Update Guide (Windows — Existing Repository)

This package is the Python-only version of the Olist analytics project.

## 1. Extract the ZIP

1. Extract `Olist_Brazilian_Ecommerce_Python_Project_GitHub.zip`.
2. Open the extracted `Olist_Brazilian_Ecommerce_Analytics` folder.
3. Confirm that it contains `README.md`, `scripts`, `Documentation`, `data`, and `visualizations`.

## 2. Replace the files in your existing GitHub repository

1. Open your existing Olist repository on GitHub.
2. Select **Add file → Upload files**.
3. Open the extracted project folder.
4. Select all items inside it, including `.gitignore`, and upload them to the repository root. Do not upload the outer folder itself.
5. Commit with the message: `Finalize Python Olist data analysis project`.

If folders from the previous non-Python project version are still present in the GitHub repository, remove them after uploading this version. This keeps the repository scope consistent with the Python-only project.

## 3. Dataset and local execution

The GitHub package excludes CSV datasets to keep the repository lightweight. Download the Olist dataset and follow `data/README.md`. Run the three Python scripts in the order shown in the root README.

## 4. Final browser check

Verify that the repository contains:

- `scripts/` with the three Python scripts.
- `Documentation/` with the five project documents.
- `visualizations/` with all 32 PNG charts.
- `README.md` with the project overview and working chart previews.

Do not upload passwords, virtual environments, caches, or local CSV files.
