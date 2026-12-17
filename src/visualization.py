
import pandas as pd
import matplotlib.pyplot as plt
import os

# Create static folder if it does not exist
os.makedirs("static", exist_ok=True)

# Load dataset
df = pd.read_csv("supermarket_sales.csv")
df["date"] = pd.to_datetime(df["date"])

# Graph 1: Top 10 product families
top_families = (
    df.groupby("family")["sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(10, 6))
top_families.sort_values().plot(kind="barh")
plt.title("Top 10 Product Families by Sales")
plt.xlabel("Total Sales")
plt.ylabel("Product Family")
plt.tight_layout()
plt.savefig("static/top_products.png")
plt.close()

# Graph 2: Sales by year
yearly_sales = df.groupby(df["date"].dt.year)["sales"].sum()

plt.figure(figsize=(10, 6))
yearly_sales.plot(kind="line", marker="o")
plt.title("Supermarket Sales by Year")
plt.xlabel("Year")
plt.ylabel("Total Sales")
plt.grid(True)
plt.tight_layout()
plt.savefig("static/yearly_sales.png")
plt.close()

print("Graphs created successfully!")
print("Check the static folder.")


# Graph 3: 30-day sales forecast
forecast = pd.read_csv("sales_forecast.csv")
forecast["Date"] = pd.to_datetime(forecast["Date"])

plt.figure(figsize=(12, 6))
plt.plot(
    forecast["Date"],
    forecast["Predicted_Sales"],
    marker="o"
)

plt.title("Next 30 Days Supermarket Sales Forecast")
plt.xlabel("Date")
plt.ylabel("Predicted Sales")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()
plt.savefig("static/sales_forecast.png")
plt.close()

print("Forecast graph created successfully!")
