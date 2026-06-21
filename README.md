# 🍫 Nassau Candy Profitability Dashboard

## Project Overview

The Nassau Candy Profitability Dashboard is a Business Intelligence and Data Analytics project developed to analyze product performance, profitability, division performance, cost behavior, and revenue concentration across Nassau Candy's product portfolio.

The project follows a complete analytics workflow including data cleaning, feature engineering, exploratory data analysis (EDA), business insight generation, and dashboard development. An interactive Streamlit dashboard was created to help stakeholders monitor key business metrics and make data-driven decisions.

---

## Dataset Information

### Dataset Name

Nassau Candy Distributor Dataset

### Dataset Size

* Records: 10,194
* Features: 18+

### Key Columns

* Order ID
* Order Date
* Ship Date
* Customer ID
* Division
* Region
* Product ID
* Product Name
* Sales
* Units Sold
* Gross Profit
* Cost

### Engineered Features

* Gross Margin Percentage
* Profit Per Unit
* Revenue Contribution Percentage
* Profit Contribution Percentage
* Margin Category
* Performance Category
* Cost Efficiency

---

## Technologies Used

### Programming Language

* Python

### Data Analysis

* Pandas
* NumPy

### Data Visualization

* Plotly
* Matplotlib

### Dashboard Development

* Streamlit

### Version Control

* Git
* GitHub

---

## Dashboard Features

### 📊 Financial Performance

* Revenue Analysis
* Profit Analysis
* Margin Analysis
* KPI Monitoring

### 🏆 Product Diagnostics

* Product Margin Leaderboard
* Product Performance Analysis
* Revenue Contribution Analysis
* Profit Contribution Analysis

### 💰 Cost & Price Analysis

* Cost Distribution Analysis
* Cost vs Sales Diagnostics
* Margin Risk Identification
* Cost Efficiency Analysis

### ⚠️ Risks & Strategic Insights

* Pareto Analysis
* Revenue Dependency Indicators
* Profit Concentration Analysis
* Strategic Recommendations

### 🔍 Interactive Filters

* Division Filter
* Date Range Selector
* Product Search
* Margin Threshold Filter
* Top N Product Selector

---

## Key Findings

* The Chocolate division generates the majority of company revenue and profit.
* Revenue and profit are highly concentrated among a small number of flagship products.
* Several products demonstrate significantly higher margins than the portfolio average.
* Cost analysis identified a number of outlier products requiring monitoring.
* Pareto analysis confirmed strong revenue concentration across top-performing products.

---

## How to Run

### 1. Clone Repository

```bash
git clone <repository-url>
cd Nassau-Candy-Profitability-Dashboard
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

### 3. Activate Environment

Windows:

```bash
.\venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run Dashboard

```bash
streamlit run dashboard/app.py
```

---

## Project Structure

```text
Nassau_Candy_Project/
│
├── dashboard/
│   └── app.py
│
├── data/
│   ├── Nassau Candy Distributor.csv
│   └── engineered_nassau_candy.csv
│
├── notebooks/
│   ├── 01_data_understanding.py
│   ├── 02_data_cleaning.py
│   ├── 03_feature_engineering.py
│   └── 04_EDA.py
│
├── reports/
│   ├── research_paper.md
│   ├── executive_summary.md
│   └── screenshots/
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Dashboard Home

![Dashboard Home](screenshots/dashboard_home.png)

## Financial Performance

![Financial Performance](screenshots/financial_performance.png)

## Product Diagnostics

![Product Diagnostics](screenshots/product_diagnostics.png)

## Cost & Price Analysis

![Cost Analysis](screenshots/cost_analysis.png)

## Risks & Strategic Insights

![Strategic Insights](screenshots/strategic_insights.png)

---

## Future Improvements

* Real-time data integration
* Advanced forecasting models
* Automated alert generation
* Customer segmentation analytics
* Product demand prediction

---

## Author

Siva Ganesh

B.Tech – Computer Science Engineering (AI & ML)

Data Analytics - Internship Project
