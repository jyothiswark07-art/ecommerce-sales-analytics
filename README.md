# E-Commerce Sales Analytics

*Analyzing E-Commerce Data to Discover Sales Trends and Business Insights

A Python-based data analytics project focused on exploring e-commerce sales data, identifying business trends, and understanding sales performance through data analysis and interactive visualizations.

This project demonstrates a practical data analytics workflow, starting with dataset generation and data cleaning, followed by exploratory data analysis, SQL queries, business KPI calculations, and an interactive Streamlit dashboard.

The dataset is synthetic and generated specifically for educational and portfolio purposes. 


## 1. Project Overview

E-commerce businesses generate large amounts of sales data every day. Analyzing this information can help businesses understand customer purchasing patterns, product performance, revenue trends, and regional sales distribution.

The purpose of this project is to explore how data analytics techniques can transform raw sales records into meaningful business insights.

Using Python, Pandas, NumPy, SQL, and visualization libraries, the project examines different aspects of e-commerce performance and presents the findings through charts and an interactive dashboard.

## 2. Business Problem

E-commerce businesses often need answers to important questions:

- Which products generate the most revenue?
- Which categories contribute the most to sales?
- Which regions have better sales performance?
- How does revenue change over time?
- What is the average value of an order?
- Which products have the highest sales volume?
- Are there noticeable changes in monthly sales performance?

Without proper analysis, identifying these patterns from raw transaction data can be difficult.

This project addresses these questions by organizing, cleaning, analyzing, and visualizing sales information.

## 3. Project Objectives

The main objectives are:

1. Generate a structured synthetic e-commerce dataset.
2. Perform data cleaning and validation.
3. Identify missing, duplicate, and inconsistent records.
4. Calculate important sales and business KPIs.
5. Analyze product, category, regional, and monthly performance.
6. Perform exploratory data analysis using Python.
7. Write SQL queries for business-related questions.
8. Build an interactive dashboard using Streamlit.
9. Present analytical findings in an understandable format.

## 4. What I Worked On

### Data Generation
- Generated sample e-commerce transaction records using Python.
- Created customer, product, category, payment, and regional information.
- Prepared data in CSV format for analysis.

### Data Cleaning
- Checked for duplicate records.
- Validated date and numerical columns.
- Reviewed missing and inconsistent values.
- Checked sales calculations.
- Prepared cleaned data for further analysis.

### Exploratory Data Analysis
- Explored overall sales performance.
- Compared revenue across products and categories.
- Examined regional sales distribution.
- Analyzed monthly revenue trends.
- Identified top-performing products.

### Business Intelligence
- Calculated business performance indicators.
- Created visual reports and charts.
- Used SQL queries to answer business questions.
- Developed an interactive dashboard for exploring sales data.

## 5. Tools and Technologies

| Technology | Purpose |
|---|---|
| Python | Data analysis and scripting |
| Pandas | Data cleaning and manipulation |
| NumPy | Numerical operations |
| Matplotlib | Static visualizations |
| Plotly | Interactive charts |
| Streamlit | Dashboard development |
| MySQL | SQL-based analysis |
| CSV | Dataset storage |
| VS Code | Development environment |
| Git & GitHub | Version control |

## 6. Dataset Description

The project uses a synthetic e-commerce dataset generated through Python.

The dataset represents sample transaction information and does not contain real customer or company records.

### Dataset Columns

| Column | Description |
|---|---|
| Order_ID | Unique order identifier |
| Order_Date | Date of the transaction |
| Customer_ID | Customer identifier |
| Product | Product purchased |
| Category | Product category |
| Quantity | Number of units purchased |
| Unit_Price | Price per unit |
| Discount | Applied discount |
| Sales | Calculated sales amount |
| Payment_Method | Payment method used |
| Region | Customer or order region |

### Data Preparation

The cleaning process includes:

- Data type validation.
- Date format conversion.
- Duplicate record identification.
- Numerical value validation.
- Sales calculation verification.
- Data quality checks.

## 7. Key Performance Indicators (KPIs)

The project focuses on the following business metrics.

### Revenue Metrics
- Total Revenue
- Average Order Value (AOV)
- Revenue by Product
- Revenue by Category
- Revenue by Region

### Order Metrics
- Total Orders
- Total Units Sold
- Average Units per Order
- Highest Value Orders

### Sales Performance Metrics
- Monthly Revenue
- Month-over-Month Revenue Change
- Top-Selling Products
- Category Contribution
- Regional Revenue Contribution

These metrics help provide a better understanding of overall sales performance.

## 8. Exploratory Data Analysis

Exploratory Data Analysis (EDA) is used to understand the dataset and identify patterns before drawing conclusions.

The project explores the following areas:

### Overall Sales Analysis
Examines total revenue, order volume, and sales distribution.

### Product Performance Analysis
Identifies products that contribute more to revenue and unit sales.

### Category Analysis
Compares sales performance across different product categories.

### Regional Analysis
Explores how sales are distributed across different geographical regions.

### Monthly Sales Analysis
Examines revenue changes over time and identifies monthly sales patterns.

### Customer Analysis
Uses available customer identifiers to explore transaction distribution and purchasing activity.

## 9. SQL Analysis

SQL queries are included to demonstrate how business questions can be answered using database queries.

The SQL file is available at:

`sql/ecommerce_analysis.sql`

Example analysis areas:

- Total sales and order count.
- Revenue by product.
- Revenue by category.
- Regional sales performance.
- Monthly revenue trends.
- Top-performing products.
- Highest-value transactions.

MySQL import is optional for this project.

## 10. Interactive Dashboard

The project includes a Streamlit dashboard that allows users to explore the available sales data interactively.

Dashboard analysis includes:

- Overall sales KPIs.
- Monthly revenue trends.
- Product performance.
- Category-wise revenue.
- Regional sales distribution.
- Top-performing products.

Plotly is used to create interactive visualizations.

The dashboard currently reads data from local CSV files.

### Dashboard Preview

Screenshots of the dashboard can be added here after running the application.

Suggested screenshots:
- Dashboard overview.
- Monthly sales trend.
- Product performance.
- Category-wise revenue.
- Regional sales analysis.

## 11. Project Structure

```text
E-Commerce-Sales-Analytics/
│
├── app.py
├── README.md
├── requirements.txt
│
├── ecommerce_sales.csv
├── ecommerce_sales_cleaned.csv
├── generate_dataset.py
│
├── src/
│   ├── generate_dataset.py
│   ├── clean_data.py
│   └── analyze_sales.py
│
├── sql/
│   └── ecommerce_analysis.sql
│
├── charts/
├── outputs/
├── data/
│
└── *.html
```

The output folders may contain charts, reports, and processed datasets generated by the project scripts.

## 12. Installation and Setup

### Requirements

Before running the project, make sure you have:

- Python installed.
- VS Code or another Python editor.
- Git installed.
- Required Python packages.

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd E-Commerce-Sales-Analytics
```

### Step 2: Create a Virtual Environment

Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### Step 3: Install Dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### Step 4: Generate the Dataset

```bash
python src/generate_dataset.py
```

Skip this step if the dataset is already available.

### Step 5: Clean the Dataset

```bash
python src/clean_data.py
```

### Step 6: Run Exploratory Analysis

```bash
python src/analyze_sales.py
```

### Step 7: Launch the Dashboard

```bash
python -m streamlit run app.py
```

Open the local Streamlit URL shown in the terminal to access the dashboard.

## 13. Expected Learning Outcomes

Working on this project provides practical exposure to:

- Python programming for data analytics.
- Data cleaning and preprocessing.
- Exploratory data analysis.
- Business KPI calculations.
- SQL querying and aggregation.
- Data visualization techniques.
- Interactive dashboard development.
- Organizing analytical projects.
- Presenting data-driven business insights.

## 14. Limitations

- The dataset is synthetic and does not represent actual business transactions.
- The project is designed for learning and demonstration.
- The dashboard currently uses local CSV files.
- Data quality flags may require additional manual review.
- The project does not currently represent a production-level analytics system.

## 15. Future Enhancements

Potential improvements include:

- Adding customer segmentation.
- Introducing customer lifetime value (CLV) analysis.
- Implementing sales forecasting.
- Adding customer retention analysis.
- Connecting the dashboard to MySQL or PostgreSQL.
- Adding automated data quality tests.
- Implementing CI workflows using GitHub Actions.
- Deploying the dashboard online.
- Adding more advanced business intelligence features.

## 16. Conclusion

This project demonstrates how Python, SQL, and data visualization tools can be used together to analyze e-commerce sales data.

By working through data generation, cleaning, analysis, and dashboard development, the project provides a practical example of converting raw transaction records into structured business information.

It also serves as a foundation for exploring more advanced data analytics and business intelligence applications.

## 17. Author
Jyothiswar

