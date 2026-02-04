# -------------------------------------------------------
# data_cleaning.py
# Purpose:
# This script cleans raw restaurant sales data and prepares
# it for analysis and AI-based querying.
# -------------------------------------------------------

import pandas as pd

# -------------------------------------------------------
# Load raw sales data
# This file contains unprocessed restaurant sales records
# -------------------------------------------------------

# Load provided dataset
df = pd.read_csv(r"D:\My all projects\restaurant-ai-agent\Sales-Data-Analysis.csv")


# Convert Date column
df["Date"] = pd.to_datetime(df["Date"], dayfirst=True, errors="coerce")

# Drop missing values
df.dropna(inplace=True)

# Create total sales column
df["total_sales"] = df["Price"] * df["Quantity"]

# Select required columns
cleaned_df = df[["Date", "Product", "Price", "Quantity", "City", "total_sales"]]

# Rename columns
cleaned_df.columns = ["date", "product", "price", "quantity", "city", "total_sales"]

# Save cleaned data
cleaned_df.to_csv("cleaned_sales_data.csv", index=False)

print("✅ Cleaned sales data saved successfully")
