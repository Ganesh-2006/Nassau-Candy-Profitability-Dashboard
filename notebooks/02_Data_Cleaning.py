import pandas as pd
df = pd.read_csv("data/Nassau Candy Distributor.csv")

# Step 24
df = df.drop_duplicates()

# Step 26
df.columns = (
    df.columns
    .str.lower()
    .str.strip()
    .str.replace(" ", "_")
    .str.replace("/", "_")
)
# Step 27
text_cols = [
    "ship_mode",
    "country_region",
    "city",
    "state_province",
    "division",
    "region",
    "product_name"
]

for col in text_cols:
    df[col] = df[col].str.strip()

# Step 28
df["order_date"] = pd.to_datetime(df["order_date"], dayfirst=True)
df["ship_date"] = pd.to_datetime(df["ship_date"], dayfirst=True)

# Step 29
print(df.info())

# Step 30
df.to_csv("data/clean_nassau_candy.csv", index=False)

print("Phase 4 Completed")