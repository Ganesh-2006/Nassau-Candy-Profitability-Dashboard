import pandas as pd

df = pd.read_csv("data/clean_nassau_candy.csv")

df["gross_margin_pct"] = (
    df["gross_profit"] / df["sales"]
) * 100

print(df[["sales", "gross_profit", "gross_margin_pct"]].head())

df["profit_per_unit"] = (
    df["gross_profit"] / df["units"]
)

print(df[["gross_profit", "units", "profit_per_unit"]].head())

total_sales = df["sales"].sum()

df["revenue_contribution_pct"] = (
    df["sales"] / total_sales
) * 100

print(df[["sales", "revenue_contribution_pct"]].head())

total_profit = df["gross_profit"].sum()

df["profit_contribution_pct"] = (
    df["gross_profit"] / total_profit
) * 100

print(df[["gross_profit", "profit_contribution_pct"]].head())

def margin_category(margin):
    if margin >= 70:
        return "High Margin"
    elif margin >= 50:
        return "Medium Margin"
    else:
        return "Low Margin"

df["margin_category"] = df["gross_margin_pct"].apply(margin_category)

print(df[["gross_margin_pct", "margin_category"]].head())

sales_median = df["sales"].median()
profit_median = df["gross_profit"].median()

def performance_category(row):
    if row["sales"] >= sales_median and row["gross_profit"] >= profit_median:
        return "Top Performer"
    elif row["sales"] >= sales_median:
        return "High Sales"
    elif row["gross_profit"] >= profit_median:
        return "High Profit"
    else:
        return "Low Performer"

df["performance_category"] = df.apply(
    performance_category,
    axis=1
)

print(
    df[
        ["sales", "gross_profit", "performance_category"]
    ].head()
)

df["cost_efficiency"] = (
    df["gross_profit"] / df["cost"]
)

print(
    df[
        ["cost", "gross_profit", "cost_efficiency"]
    ].head()
)

df.to_csv(
    "data/engineered_nassau_candy.csv",
    index=False
)

print("Phase 5 Completed")