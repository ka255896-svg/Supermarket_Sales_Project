
import pandas as pd

# Load real supermarket sales data
df = pd.read_csv("supermarket_sales.csv")

# Convert date column
df["date"] = pd.to_datetime(df["date"])

print("SUPERMARKET SALES ANALYSIS")
print("=========================")

# 1. Total sales
print("\nTotal Sales:")
print(df["sales"].sum())

# 2. Sales by product family
print("\nTop 10 Product Families:")
print(
    df.groupby("family")["sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

# 3. Sales by store
print("\nTop 10 Stores:")
print(
    df.groupby("store_nbr")["sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

# 4. Sales by year
print("\nSales by Year:")
print(df.groupby(df["date"].dt.year)["sales"].sum())

# 5. Sales by month
print("\nSales by Month:")
print(df.groupby(df["date"].dt.month)["sales"].sum())

print("\nAnalysis completed successfully!")
