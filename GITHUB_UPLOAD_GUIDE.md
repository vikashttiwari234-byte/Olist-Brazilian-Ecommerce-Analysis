# GitHub Upload Guide (Windows)

## Which ZIP should I use?
- `Olist_Brazilian_Ecommerce_GitHub.zip`: lightweight repository copy without CSV datasets. Use this to publish to GitHub.
- `Olist_Brazilian_Ecommerce_Full_Project.zip`: complete local backup including raw and cleaned CSV files. Keep this on your computer.

The GitHub copy excludes CSV data because the geolocation files are large. The README explains how to download the public dataset and place the files locally.

## Option A – Git command line

1. Create a **new empty repository** on GitHub.com. Do not add a README, license, or `.gitignore` there because this project already contains them.
2. Extract `Olist_Brazilian_Ecommerce_GitHub.zip`.
3. Open the extracted `Olist_Brazilian_Ecommerce_GitHub` folder.
4. Open PowerShell in that folder.
5. Run these commands one at a time, replacing the URL with your own GitHub repository URL:

```powershell
git init
git add .
git status
git commit -m "Initial commit: Olist analytics portfolio project"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
git push -u origin main
```

Before `git commit`, check `git status`. CSV datasets should not appear because `.gitignore` excludes them.

If PowerShell says `git` is not recognized, install Git for Windows or use GitHub Desktop.

## Option B – GitHub Desktop

1. Install and open GitHub Desktop.
2. Create an empty repository on GitHub.com.
3. Extract the GitHub ZIP.
4. In GitHub Desktop, use **File → Add Local Repository** and select the extracted folder. If it is not yet a Git repository, choose the option to create a repository at that local path.
5. Review the changed files. CSV files should not be included.
6. Commit the files with the message `Initial commit: Olist analytics portfolio project`.
7. Publish/push the repository to GitHub.

## Important
- Do not upload passwords, API keys, or private information.
- Do not force-add the large CSV files.
- The Power BI folder currently contains the model/DAX/dashboard build kit. The native `.pbix` report must be built and saved in Power BI Desktop before describing the dashboard as completed.
- MySQL schema and query files are prepared, but run them in MySQL 8.0 and complete the validation script before claiming live SQL execution.
