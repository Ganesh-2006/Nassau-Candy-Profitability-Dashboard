import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/engineered_nassau_candy.csv")

# print("Dataset Shape:", df.shape)

# print("\nColumns:")
# print(df.columns.tolist())

# print("\nDataset Info:")
# print(df.info())

# print("\n===== BUSINESS KPIs =====")

# print("Total Revenue:", round(df["sales"].sum(), 2))

# print("Total Profit:", round(df["gross_profit"].sum(), 2))

# print("Total Cost:", round(df["cost"].sum(), 2))

# print("Total Units Sold:", df["units"].sum())

# print("Average Margin %:",
#       round(df["gross_margin_pct"].mean(), 2))

# print("\nRevenue Statistics")
# print(df["sales"].describe())

# print("\nTop 10 Revenue Products")

# top_revenue = (
#     df.groupby("product_name")["sales"]
#     .sum()
#     .sort_values(ascending=False)
# )

# print(top_revenue.head(10))

# print("\nProfit Statistics")
# print(df["gross_profit"].describe())

# print("\nTop 10 Profit Products")

# top_profit = (
#     df.groupby("product_name")["gross_profit"]
#     .sum()
#     .sort_values(ascending=False)
# )

# print(top_profit.head(10))

# print("\nCost Statistics")
# print(df["cost"].describe())

# print("\nTop 10 Cost Products")

# top_cost = (
#     df.groupby("product_name")["cost"]
#     .sum()
#     .sort_values(ascending=False)
# )

# print(top_cost.head(10))

# print("\nUnits Statistics")
# print(df["units"].describe())

# print("\nTop 10 Products by Units Sold")

# top_units = (
#     df.groupby("product_name")["units"]
#     .sum()
#     .sort_values(ascending=False)
# )

# print(top_units.head(10))

# print("\nMargin Statistics")
# print(df["gross_margin_pct"].describe())

# print("\nAverage Margin by Product")

# margin_by_product = (
#     df.groupby("product_name")["gross_margin_pct"]
#     .mean()
#     .sort_values(ascending=False)
# )

# print(margin_by_product)

# product_summary = (
#     df.groupby("product_name")
#     .agg({
#         "sales": "sum",
#         "gross_profit": "sum",
#         "units": "sum",
#         "gross_margin_pct": "mean",
#         "cost_efficiency": "mean"
#     })
#     .sort_values(
#         by="gross_profit",
#         ascending=False
#     )
# )

# print(product_summary)

# print("\nDivision Performance")

# division_summary = (
#     df.groupby("division")
#     .agg({
#         "sales": "sum",
#         "gross_profit": "sum",
#         "units": "sum",
#         "gross_margin_pct": "mean"
#     })
#     .sort_values(by="gross_profit", ascending=False)
# )

# print(division_summary)

# print("\nRegional Performance")

# region_summary = (
#     df.groupby("region")
#     .agg({
#         "sales": "sum",
#         "gross_profit": "sum",
#         "units": "sum",
#         "gross_margin_pct": "mean"
#     })
#     .sort_values(by="gross_profit", ascending=False)
# )

# print(region_summary)

# print(df.columns.tolist())

# revenue_rank = (
#     df.groupby('product_name')['sales']
#     .sum()
#     .sort_values(ascending=False)
#     .reset_index()
# )

# print("\nTop 10 Products by Revenue")
# print(revenue_rank.head(10))

# profit_rank = (
#     df.groupby('product_name')['gross_profit']
#     .sum()
#     .sort_values(ascending=False)
#     .reset_index()
# )

# print("\nTop 10 Products by Profit")
# print(profit_rank.head(10))

# margin_rank = (
#     df.groupby('product_name')['gross_margin_pct']
#     .mean()
#     .sort_values(ascending=False)
#     .reset_index()
# )

# print("\nTop 10 Products by Margin")
# print(margin_rank.head(10))

# cost_rank = (
#     df.groupby('product_name')['cost']
#     .sum()
#     .sort_values(ascending=False)
#     .reset_index()
# )

# print(cost_rank.head(10))

# ============================================
# Step 57: Division Revenue Analysis
# ============================================

# division_revenue = (
#     df.groupby('division')['sales']
#     .sum()
#     .sort_values(ascending=False)
#     .reset_index()
# )

# print("\nDivision Revenue")
# print(division_revenue)

# plt.figure(figsize=(8,5))

# sns.barplot(
#     data=division_revenue,
#     x='division',
#     y='sales'
# )

# plt.title('Revenue by Division')
# plt.xlabel('Division')
# plt.ylabel('Total Revenue')

# plt.tight_layout()
# plt.show()

# division_profit = (
#     df.groupby('division')['gross_profit']
#     .sum()
#     .sort_values(ascending=False)
#     .reset_index()
# )

# print("\nDivision Profit")
# print(division_profit)

# ============================================
# Step 59: Division Margin Analysis
# ============================================

# division_margin = (
#     df.groupby('division')['gross_margin_pct']
#     .mean()
#     .sort_values(ascending=False)
#     .reset_index()
# )

# print("\nDivision Margin")
# print(division_margin)

# product_cost = (
#     df.groupby('product_name')['cost']
#     .sum()
#     .sort_values(ascending=False)
#     .reset_index()
# )

# print("\nProduct Cost Analysis")
# print(product_cost.head(10))

# print("=" * 60)
# print("STEP 64: PRODUCT COST ANALYSIS")
# print("=" * 60)

# product_cost = (
#     df.groupby('product_name')['cost']
#     .sum()
#     .sort_values(ascending=False)
#     .reset_index()
# )

# print(product_cost)

# plt.figure(figsize=(12,6))

# sns.barplot(
#     data=product_cost.head(10),
#     x='cost',
#     y='product_name'
# )
# plt.title('Top 10 Products by Total Cost')
# plt.xlabel('Total Cost')
# plt.ylabel('Product')

# plt.tight_layout()
# plt.show()

# print("=" * 60)
# print("STEP 65: DIVISION COST ANALYSIS")
# print("=" * 60)

# division_cost = (
#     df.groupby('division')['cost']
#     .sum()
#     .sort_values(ascending=False)
#     .reset_index()
# )

# print(division_cost)
# plt.figure(figsize=(8,5))
# sns.barplot(
#     data=division_cost,
#     x='division',
#     y='cost'
# )
# plt.title('Total Cost by Division')
# plt.xlabel('Division')
# plt.ylabel('Cost')
# plt.tight_layout()
# plt.show()

# print("=" * 60)
# print("STEP 66: COST DISTRIBUTION")
# print("=" * 60)

# print(df['cost'].describe())
# plt.figure(figsize=(8,5))
# sns.histplot(df['cost'], bins=30, kde=True)
# plt.title('Cost Distribution')
# plt.xlabel('Cost')
# plt.ylabel('Frequency')
# plt.tight_layout()
# plt.show()

# print("=" * 60)
# print("STEP 67: COST OUTLIERS")
# print("=" * 60)

# Q1 = df['cost'].quantile(0.25)
# Q3 = df['cost'].quantile(0.75)

# IQR = Q3 - Q1

# lower_bound = Q1 - 1.5 * IQR
# upper_bound = Q3 + 1.5 * IQR

# cost_outliers = df[
#     (df['cost'] < lower_bound) |
#     (df['cost'] > upper_bound)
# ]

# print("Lower Bound:", round(lower_bound, 2))
# print("Upper Bound:", round(upper_bound, 2))
# print("Number of Outliers:", len(cost_outliers))

# print("\nTop Cost Outliers")
# print(
#     cost_outliers[['product_name', 'cost']]
#     .sort_values('cost', ascending=False)
#     .head(20)
# )

# print("=" * 60)
# print("STEP 68: COST DRIVERS")
# print("=" * 60)

# cost_drivers = (
#     df.groupby('product_name')['cost']
#     .sum()
#     .sort_values(ascending=False)
#     .reset_index()
# )

# cost_drivers['cost_contribution_pct'] = (
#     cost_drivers['cost'] /
#     cost_drivers['cost'].sum()
# ) * 100

# print(cost_drivers.head(10))

# print("=" * 60)
# print("STEP 69: COST EFFICIENCY")
# print("=" * 60)

# cost_efficiency_analysis = (
#     df.groupby('product_name')['cost_efficiency']
#     .mean()
#     .sort_values(ascending=False)
#     .reset_index()
# )

# print(cost_efficiency_analysis.head(15))

# print("=" * 60)
# print("STEP 70: REVENUE CONTRIBUTION ANALYSIS")
# print("=" * 60)

# revenue_pareto = (
#     df.groupby('product_name')['sales']
#     .sum()
#     .sort_values(ascending=False)
#     .reset_index()
# )

# revenue_pareto['revenue_contribution_pct'] = (
#     revenue_pareto['sales'] /
#     revenue_pareto['sales'].sum()
# ) * 100

# print(revenue_pareto)

print("=" * 60)
print("STEP 71: PROFIT CONTRIBUTION ANALYSIS")
print("=" * 60)

profit_pareto = (
    df.groupby('product_name')['gross_profit']
    .sum()
    .sort_values(ascending=False)
    .reset_index()
)

profit_pareto['profit_contribution_pct'] = (
    profit_pareto['gross_profit']
    / profit_pareto['gross_profit'].sum()
) * 100

print(profit_pareto)