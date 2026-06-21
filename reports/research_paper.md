# Nassau Candy Product Profitability Analysis

## Abstract

This project focuses on analyzing the profitability performance of Nassau Candy products using data analytics and business intelligence techniques. The objective is to identify high-performing products, evaluate division-level profitability, analyze cost behavior, and measure revenue concentration across the product portfolio.

The project follows a complete analytics workflow consisting of data understanding, data cleaning, feature engineering, exploratory data analysis, business insight generation, and interactive dashboard development. Various profitability metrics such as gross profit, gross margin percentage, profit per unit, revenue contribution percentage, and profit contribution percentage were calculated to support business decision-making.

The analysis revealed that a small number of flagship products generate the majority of company revenue and profit, indicating strong product concentration. The Chocolate division significantly outperforms other divisions in terms of revenue and profitability. Cost diagnostics and Pareto analysis further highlighted opportunities for improving product portfolio management and profitability optimization.

An interactive Streamlit dashboard was developed to enable business users to explore product performance, division profitability, cost distribution, margin analysis, and revenue concentration through dynamic visualizations and filters.

**Keywords:** Data Analytics, Business Intelligence, Product Profitability, Streamlit Dashboard, Revenue Analysis, Profitability Analysis, Nassau Candy.

## 1. Introduction

In today's competitive consumer goods market, organizations rely heavily on data-driven decision-making to improve profitability and operational efficiency. Understanding which products generate the highest revenue, profit, and margins is essential for optimizing business performance and strategic planning.

Nassau Candy is a confectionery distribution business that offers a diverse portfolio of products across multiple divisions. With a large number of products and transactions, identifying profitable products and understanding cost behavior becomes a critical business requirement.

The primary objective of this project is to analyze product profitability using historical sales and cost data. The analysis aims to identify high-performing products, evaluate division-level performance, investigate cost structures, and assess revenue concentration within the product portfolio.

To achieve these objectives, a complete data analytics workflow was implemented. The workflow includes data cleaning, feature engineering, exploratory data analysis (EDA), business insight generation, and dashboard development. Advanced profitability metrics were calculated to support deeper business understanding and decision-making.

The final outcome of the project is an interactive Streamlit dashboard that enables stakeholders to explore profitability trends, compare divisions, analyze cost drivers, and identify strategic opportunities for business growth.

## 2. Dataset Description

The dataset used in this project contains transactional sales data for Nassau Candy products. The data captures information related to orders, customers, products, sales performance, and profitability.

### Key Attributes

* Order ID
* Order Date
* Ship Date
* Customer ID
* City
* State/Province
* Region
* Division
* Product ID
* Product Name
* Sales
* Units Sold
* Gross Profit
* Cost

### Engineered Features

Additional business metrics were created during the feature engineering phase:

* Gross Margin Percentage
* Profit Per Unit
* Revenue Contribution Percentage
* Profit Contribution Percentage
* Margin Category
* Performance Category
* Cost Efficiency

These engineered features enabled deeper profitability analysis and improved the quality of business insights generated throughout the project.

### Analytical Objectives

The dataset was analyzed to answer the following business questions:

1. Which products generate the highest revenue?
2. Which products generate the highest profit?
3. Which products have the strongest margins?
4. How do divisions compare in revenue and profitability?
5. What is the relationship between cost and sales performance?
6. How concentrated is company revenue among top-performing products?
7. Which products represent profitability risks?

The answers to these questions form the foundation of the business recommendations presented in this report.

## 3. Data Cleaning Methodology

Data quality plays a critical role in ensuring accurate analytical results. Before performing any analysis, the dataset was subjected to a comprehensive data cleaning process.

### Data Quality Assessment

The following validation checks were performed:

* Missing value analysis
* Duplicate record detection
* Numerical field validation
* Date field validation
* Categorical field validation
* Consistency checks across business attributes

### Data Cleaning Activities

The following cleaning operations were applied:

1. Removal of duplicate records.
2. Standardization of column names.
3. Standardization of categorical text values.
4. Validation and correction of data types.
5. Verification of cleaned dataset integrity.

### Outcome

The cleaning process ensured that the dataset was accurate, consistent, and ready for further analysis. The resulting clean dataset served as the foundation for feature engineering and exploratory data analysis.

## 4. Feature Engineering

To improve analytical capabilities, several business-oriented metrics were created from the original dataset.

### Gross Margin Percentage

Gross Margin Percentage measures the proportion of sales revenue retained after accounting for product costs.

Formula:

Gross Margin % = (Gross Profit / Sales) × 100

### Profit Per Unit

Profit Per Unit evaluates the profitability generated by each unit sold.

Formula:

Profit Per Unit = Gross Profit / Units Sold

### Revenue Contribution Percentage

This metric measures the contribution of each product toward total company revenue.

Formula:

Revenue Contribution % = (Product Revenue / Total Revenue) × 100

### Profit Contribution Percentage

This metric measures the contribution of each product toward total company profit.

Formula:

Profit Contribution % = (Product Profit / Total Profit) × 100

### Margin Category

Products were categorized into profitability bands based on their margin performance.

### Performance Category

Products were classified according to their revenue and profitability contribution.

### Cost Efficiency

Cost efficiency was calculated to evaluate how effectively product costs generate sales revenue.

Formula:

Cost Efficiency = Sales / Cost

### Outcome

The engineered features provided additional dimensions for evaluating product profitability, division performance, cost efficiency, and revenue concentration.

## 5. Exploratory Data Analysis (EDA)

Exploratory Data Analysis was performed to understand overall business performance and identify key profitability patterns.

### Revenue Analysis

Revenue analysis was conducted to identify the highest revenue-generating products and divisions. The analysis revealed that a small number of flagship products contribute the majority of company revenue.

### Profit Analysis

Profit analysis focused on identifying products that generate the highest gross profit. Results indicated strong concentration of profitability among a limited set of products.

### Cost Analysis

Cost behavior was examined through product-level and division-level analysis. Cost distributions, outliers, and cost drivers were identified to evaluate operational efficiency.

### Margin Analysis

Gross margin percentages were analyzed to determine which products and divisions deliver the strongest profitability relative to sales.

### Product Performance Analysis

Products were ranked based on revenue, profit, margin percentage, and cost efficiency. High-performing and low-performing products were identified.

### Division Performance Analysis

The Chocolate division emerged as the strongest performing division across revenue, profit, and margin metrics.

### Pareto Analysis

Pareto analysis was performed to evaluate revenue and profit concentration. The results demonstrated that a small number of products account for the majority of business performance, highlighting concentration risk.

The findings generated through EDA formed the basis for strategic business recommendations and dashboard development.

## 6. Key Findings

The analysis produced several important business findings related to revenue generation, profitability, cost behavior, and product concentration.

### Revenue Findings

* The Chocolate division generates the vast majority of company revenue.
* Revenue generation is highly concentrated among a small number of flagship Wonka products.
* The top-performing products account for a significant portion of overall business revenue.

### Profit Findings

* Product profitability follows a similar pattern to revenue concentration.
* A small group of products contributes the majority of company profit.
* Several products contribute minimal profit despite remaining part of the product portfolio.

### Margin Findings

* High-margin products consistently demonstrate strong profitability performance.
* The Chocolate division achieves the strongest margin performance among all divisions.
* Margin analysis reveals opportunities to prioritize products with superior profitability characteristics.

### Cost Findings

* Product costs are concentrated among a limited number of products.
* Cost outliers were identified within the product portfolio.
* Most products operate within a controlled and predictable cost range.

### Pareto Findings

* Revenue and profit concentration follow the Pareto Principle.
* A relatively small percentage of products contributes the majority of business value.
* The business demonstrates measurable dependence on flagship products for overall performance.

### Strategic Findings

* Product portfolio performance is heavily dependent on a limited set of high-performing products.
* Concentration risk exists if demand declines for key flagship products.
* Opportunities exist to strengthen diversification and improve performance among lower-contributing products.

## 7. Business Recommendations

Based on the analytical findings, several strategic recommendations are proposed.

### Recommendation 1: Strengthen High-Performing Products

The company should continue investing in its top-performing products because they generate the majority of revenue and profit. Marketing, inventory planning, and customer engagement efforts should prioritize these products.

### Recommendation 2: Reduce Revenue Concentration Risk

Heavy dependence on a small number of products creates business risk. The company should expand and promote secondary products to diversify revenue streams.

### Recommendation 3: Improve Low-Performing Products

Products with weak profitability should be reviewed to determine whether pricing, cost structure, or marketing adjustments can improve performance.

### Recommendation 4: Monitor Cost Outliers

Products exhibiting unusually high costs should be monitored regularly. Cost optimization initiatives may improve overall profitability.

### Recommendation 5: Expand High-Margin Opportunities

Products demonstrating strong margin performance should be prioritized for growth initiatives because they generate greater profitability per unit of sales.

### Recommendation 6: Utilize Dashboard Monitoring

The Streamlit dashboard developed during this project should be used as a decision-support tool for monitoring profitability, division performance, and cost behavior on an ongoing basis.

## 8. Conclusion

This project successfully analyzed Nassau Candy's product profitability using a comprehensive data analytics workflow. Through data cleaning, feature engineering, exploratory analysis, profitability evaluation, cost diagnostics, and dashboard development, valuable business insights were generated.

The analysis revealed that a small number of flagship products drive the majority of company revenue and profit. The Chocolate division consistently outperforms other divisions and serves as the primary contributor to business success. Cost diagnostics and margin analysis identified opportunities for improving efficiency and reducing profitability risks.

An interactive Streamlit dashboard was developed to transform analytical findings into an accessible business intelligence solution. The dashboard enables stakeholders to explore product performance, division metrics, cost behavior, and revenue concentration through dynamic visualizations and filters.

Overall, the project demonstrates how data analytics and business intelligence techniques can support strategic decision-making, improve profitability management, and enhance organizational performance.
