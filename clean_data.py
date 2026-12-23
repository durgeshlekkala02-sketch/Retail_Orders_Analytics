import pandas as pd
import glob
import os

# STEP 1: Find CSV file
csv_files = glob.glob("data/*.csv")

if not csv_files:
    raise FileNotFoundError("No CSV file found!")

# STEP 2: Read dataset
df = pd.read_csv(csv_files[0])

print("Original dataset shape:", df.shape)

# STEP 3: Standardize column names
df.columns = (
    df.columns
    .str.lower()
    .str.strip()
    .str.replace(" ", "_")
)

# STEP 4: Replace invalid values
df.replace(
    ["Not Available", "unknown", "Unknown", ""],
    pd.NA,
    inplace=True
)

# STEP 5: Remove duplicate records
df=df.drop_duplicates()
# Fill missing shipping modes
df["ship_mode"] = df["ship_mode"].fillna("Unknown")

# STEP 6: Convert numeric columns
numeric_columns = [
    "list_price",
    "discount_percent",
    "cost_price",
    "quantity"
]

for col in numeric_columns:
    if col in df.columns:
        df[col] = pd.to_numeric(
            df[col], errors="coerce"
        )

# STEP 7: Calculate discount amount
if "list_price" in df.columns and "discount_percent" in df.columns:
    df["discount"] = (
        df["list_price"] *
        df["discount_percent"] / 100
    )

# STEP 8: Calculate sale price
if "list_price" in df.columns and "discount" in df.columns:
    df["sale_price"] = (
        df["list_price"] - df["discount"]
    )

# STEP 9: Calculate profit
if "sale_price" in df.columns and "cost_price" in df.columns:
    df["profit"] = (
        df["sale_price"] - df["cost_price"]
    )

# STEP 10: Convert order date
if "order_date" in df.columns:
    df["order_date"] = pd.to_datetime(
        df["order_date"],
        errors="coerce"
    )

# STEP 11: Remove original price columns
columns_to_drop = [
    "list_price",
    "discount_percent",
    "cost_price"
]

df=df.drop(
    columns=columns_to_drop,
    errors="ignore"
)

# STEP 12: Save cleaned dataset
df.to_csv(
    "data/cleaned_orders.csv",
    index=False
)

print("\nData cleaning completed!")
print("Cleaned dataset shape:", df.shape)
print("\nCleaned columns:")
print(df.columns.tolist())

print("\nFirst five cleaned records:")
print(df.head())

print("\nMissing values:")
print(df.isnull().sum())