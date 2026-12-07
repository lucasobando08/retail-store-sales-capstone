# Retail Store Sales Capstone

**Video presentation link:** ADD YOUR PUBLIC YOUTUBE VIDEO LINK HERE BEFORE SUBMITTING.

## Project overview
This project analyzes retail store sales for 2025 using Python. It cleans the raw data, calculates revenue, answers five business questions, and saves five charts.

## Files
- `capstone_retail.py` — Python analysis script.
- `data/capstone_retail.csv` — original source dataset.
- `charts/` — five generated PNG charts.
- `retail_report.pdf` — written report with findings and charts.
- `video_script.txt` — suggested presentation script.

## How to run
1. Install Python 3 if it is not already installed.
2. Install the required packages:
   `python -m pip install pandas matplotlib`
3. Open a terminal in this project folder.
4. Run:
   `python capstone_retail.py`

The script reads the CSV from the `data` folder and saves the charts in the `charts` folder.

## Cleaning decisions
The script parses dates and numeric columns, removes dollar signs from prices, standardizes product category labels, labels missing regions as `Unknown`, and removes rows with missing required analysis fields. It excludes nonpositive prices/quantities and quantities over 100. The source contains three records with a quantity of 9,999, which are treated as likely data-entry errors. Quantities up to 100 are retained.

## Main results (from the cleaned data)
- Cleaned records: 4,640
- Calculated revenue: $1,968,897.99
- Highest-revenue category: Electronics ($801,054.43)
- Highest-revenue region: South ($606,607.69)
- Highest-revenue customer segment: Corporate ($954,785.27)
- Highest-revenue month: 2025-12 ($210,775.29)
- Most units sold: Office Supplies (6,800 units)

**Before submitting:** replace the video placeholder above with your actual public YouTube link and verify that your instructor accepts the documented cleaning rules.
