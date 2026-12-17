
import pandas as pd

# Load the Kaggle training dataset
df = pd.read_csv("kaggle_data/train.csv")

# Convert date column
df["date"] = pd.to_datetime(df["date"])

# Display dataset information
print("DATASET INFORMATION")
print("-------------------")
print(df.head())

print("\nDataset shape:", df.shape)
print("\nMissing values:")
print(df.isnull().sum())

# Save the dataset in the main project folder
df.to_csv("supermarket_sales.csv", index=False)

print("\nDataset prepared successfully!")
