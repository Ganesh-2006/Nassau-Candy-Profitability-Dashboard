import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Display all columns
pd.set_option('display.max_columns', None)

# Load Dataset
df = pd.read_csv("data/Nassau Candy Distributor.csv")

# Step 7: Load Dataset
print("Dataset Loaded Successfully")

# Step 8: Inspect Dataset Shape
# print(f"\nDataset Shape: {df.shape}")

# # Step 9: Review Dataset Columns
# print("\nColumns:")
# for col in df.columns:
#     print(col)

# # Step 10: Analyze Data Types
# print("\nData Types:")
# print(df.dtypes)

# # Step 11: Understand Business Meaning of Columns
# print("\nFirst 5 Records:")
# print(df.head())

# print("\nKey Metrics Columns:")
# print("Sales")
# print("Units")
# print("Gross Profit")
# print("Cost")

# print("\nUnique Products:")
# print(df["Product Name"].nunique())

# print("\nUnique Divisions:")
# print(df["Division"].unique())

# print("\nNumber of Divisions:")
# print(df["Division"].nunique())

# print(df.columns.tolist())

# print("\nUnique Regions:")
# print(df["Region"].unique())

# print("\nNumber of Regions:")
# print(df["Region"].nunique())

# print("\nMissing Values:")
# print(df.isnull().sum())

# print("\nDuplicate Records:")
# print(df.duplicated().sum())

# print("\nNumerical Summary:")
# print(df[["Sales", "Units", "Gross Profit", "Cost"]].describe())

# print("\nNumerical Summary:")
# print(df[["Sales", "Units", "Gross Profit", "Cost"]].describe())

# print("\nOrder Date Range:")
# print(df["Order Date"].min())
# print(df["Order Date"].max())

# print("\nShip Date Range:")
# print(df["Ship Date"].min())
# print(df["Ship Date"].max())

# print("\nShip Modes:")
# print(df["Ship Mode"].unique())

# print("\nCountries:")
# print(df["Country/Region"].unique())

# print("\nDivisions:")
# print(df["Division"].unique())

# print("\nRegions:")
# print(df["Region"].unique())

