import pandas as pd

# Load sales data
df = pd.read_csv("sales_data.csv")

# Display first 5 rows
print("First 5 rows:")
print(df.head())

# Basic information
print("\nDataset Information:")
print(df.info())

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Basic statistics
print("\nBasic Statistics:")
print(df.describe())

# Total sales
if "Sales" in df.columns:
    print("\nTotal Sales:", df["Sales"].sum())

# Average sales
if "Sales" in df.columns:
    print("Average Sales:", df["Sales"].mean())

# Save cleaned data
df.to_csv("cleaned_sales_data.csv", index=False)

print("\nAnalysis completed successfully!")