"""
Python for Business Capstone: Retail Store Sales
Run from the project root with: python capstone_retail.py

Required packages:
    pandas
    matplotlib

This program loads the raw CSV, cleans it, answers five business questions,
and saves five charts in the charts/ folder.
"""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

# Locate project folders relative to this script.
BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "capstone_retail.csv"
CHART_DIR = BASE_DIR / "charts"
CHART_DIR.mkdir(exist_ok=True)

# 1. Load the original dataset.
df = pd.read_csv(DATA_FILE)
print("Original rows:", len(df))

# 2. Convert columns to useful data types.
df["Order Date"] = pd.to_datetime(df["Order Date"], errors="coerce")
# Remove dollar signs and commas before converting Unit Price to a number.
df["Unit Price"] = pd.to_numeric(
    df["Unit Price"].astype(str).str.replace(r"[$,]", "", regex=True),
    errors="coerce"
)
df["Quantity Sold"] = pd.to_numeric(df["Quantity Sold"], errors="coerce")

# 3. Standardize inconsistent category spelling and capitalization.
category_map = {
    "electronics": "Electronics",
    "electronix": "Electronics",
    "office supplies": "Office Supplies",
    "furniture": "Furniture",
    "furnitu re": "Furniture",
    "clothing": "Clothing",
    "home decor": "Home Decor",
    "toys": "Toys",
    "sporting goods": "Sporting Goods",
    "appliances": "Appliances"
}
df["Product Category"] = (
    df["Product Category"].astype(str).str.strip().str.lower().map(category_map)
)

# Keep missing regions as "Unknown" rather than deleting otherwise useful sales.
df["Region"] = df["Region"].fillna("Unknown").astype(str).str.strip().str.title()
df["Customer Segment"] = (
    df["Customer Segment"].astype(str).str.strip().str.title()
)

# 4. Remove records that cannot be used for reliable sales calculations.
df = df.dropna(subset=[
    "Order Date", "Product Category", "Unit Price", "Quantity Sold"
])
df = df[(df["Unit Price"] > 0) & (df["Quantity Sold"] > 0)]
# The source contains three 9,999-unit records, which are treated as obvious
# data-entry errors. Quantities up to 100 are retained as possible bulk orders.
df = df[df["Quantity Sold"] <= 100].copy()

# 5. Create revenue and month columns for analysis.
df["Revenue"] = df["Unit Price"] * df["Quantity Sold"]
df["Month"] = df["Order Date"].dt.to_period("M").astype(str)
print("Clean rows:", len(df))
print("Rows removed:", 5000 - len(df))
print(f"Total revenue: ${df['Revenue'].sum():,.2f}")

# Helper function to create and save a bar chart.
def save_bar_chart(series, title, xlabel, ylabel, filename, horizontal=False):
    plt.figure(figsize=(9, 5))
    if horizontal:
        series.sort_values().plot(kind="barh")
    else:
        series.plot(kind="bar")
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.tight_layout()
    plt.savefig(CHART_DIR / filename, dpi=160)
    plt.close()

# Business Question 1: Which product category generates the most revenue?
category_revenue = df.groupby("Product Category")["Revenue"].sum().sort_values(ascending=False)
print("\\nQ1 - Revenue by category:")
print(category_revenue.round(2))
save_bar_chart(category_revenue, "Revenue by Product Category",
               "Product Category", "Revenue ($)", "01_revenue_by_category.png")

# Business Question 2: Which region generates the most revenue?
region_revenue = df.groupby("Region")["Revenue"].sum().sort_values(ascending=False)
print("\\nQ2 - Revenue by region:")
print(region_revenue.round(2))
save_bar_chart(region_revenue, "Revenue by Region",
               "Region", "Revenue ($)", "02_revenue_by_region.png")

# Business Question 3: Which customer segment generates the most revenue?
segment_revenue = df.groupby("Customer Segment")["Revenue"].sum().sort_values(ascending=False)
print("\\nQ3 - Revenue by customer segment:")
print(segment_revenue.round(2))
save_bar_chart(segment_revenue, "Revenue by Customer Segment",
               "Customer Segment", "Revenue ($)", "03_revenue_by_segment.png")

# Business Question 4: Which month has the highest revenue?
monthly_revenue = df.groupby("Month")["Revenue"].sum().sort_index()
print("\\nQ4 - Monthly revenue:")
print(monthly_revenue.round(2))
plt.figure(figsize=(9, 5))
monthly_revenue.plot(marker="o")
plt.title("Monthly Revenue During 2025")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(CHART_DIR / "04_monthly_revenue.png", dpi=160)
plt.close()

# Business Question 5: Which category sells the most units?
category_units = df.groupby("Product Category")["Quantity Sold"].sum().sort_values(ascending=False)
print("\\nQ5 - Units sold by category:")
print(category_units)
save_bar_chart(category_units, "Units Sold by Product Category",
               "Product Category", "Units Sold", "05_units_by_category.png",
               horizontal=True)

print("\\nFinished. Five charts were saved in the charts folder.")
