# Campus Computer Lab Help Desk

CS-117 Introduction to ICT, Open-Ended Lab (Class 2K26-CS16).
Author: Abdul Rafay Butt (585492). All data is fictional.

A small help desk solution for a university computer lab: a web page that
explains how to report problems, a cleaned device database, a backup time
estimator, and a cloud/VM plan.

## Files

| File | Purpose |
|------|---------|
| `index.html`, `style.css`, `logo.svg` | One-page help desk site |
| `devices_raw.csv` | Original messy starter data |
| `clean_data.py` | Cleans the raw CSV and builds the database |
| `devices_clean.csv`, `devices.db` | Cleaned data and SQLite database |
| `queries.sql` | Three queries for lab staff |
| `backup_estimator.py` | Backup size, fit and time calculator |
| `report.md` | Full report with evidence and plans |

## How to run

**Web page**

```
python -m http.server 8000
```
Then open http://localhost:8000 in a browser.

**Data cleaning and database**

```
python clean_data.py
```
Open `devices.db` in DB Browser for SQLite and run `queries.sql`.

**Backup estimator**

```
python backup_estimator.py
```
Enter the number of files, each file size (MB), available storage (GB),
speed (Mbps) and number of backup copies.
