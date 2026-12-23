# Retail Orders Analytics

An end-to-end data analytics project transforming raw retail orders data into an interactive 5-page Power BI dashboard using **Python**, **SQL Server**, and **Power BI Desktop**.

## Project Overview
- **Goal:** Extract, clean, load, and visualize retail orders data to analyze revenue, profit, product performance, regional trends, and customer segments.
- **Dataset:** 9,994 retail order records (16 columns) sourced from Kaggle.
- **Key Metrics:**
  - **Total Revenue:** ~2.22M (`SUM(sale_price)`)
  - **Total Profit:** ~205.17K (`SUM(profit)`)
  - **Total Orders:** ~10K (`DISTINCTCOUNT(order_id)`)
  - **Total Quantity:** ~38K (`SUM(quantity)`)

## Technology Stack
- **Python:** `pandas`, `sqlalchemy`, `pyodbc`, `kaggle`
- **Database:** SQL Server (`retail_analytics`, table `dbo.orders`) & SSMS
- **Visualization:** Power BI Desktop (connected directly to SQL Server)
- **Version Control:** Git & GitHub

## Repository Structure
- `extract.py` — Downloads and extracts the dataset from Kaggle.
- `clean_data.py` — Cleans and standardizes the dataset (9,994 rows, 16 columns).
- `load_data.py` — Loads the cleaned data into SQL Server (`retail_analytics.dbo.orders`).
- `Retail_Orders_Analytics.pbix.pbix` — Interactive Power BI report.
- `requirements.txt` — Python package dependencies.
- `.gitignore` — Excludes `venv/`, raw data, cache files, and credentials.

## Power BI Dashboard Pages
1. **Sales Overview:** KPI cards (Total Revenue, Total Profit, Total Orders, Total Quantity), Monthly Revenue Trend line chart, and Sales by Category.
2. **Profit Analysis:** Profit by Sub-Category and Profit by Category.
3. **Product Analysis:** Top 10 Products by Revenue (`product_id`), Quantity Sold by Sub-Category, and Product Performance Details table.
4. **Regional Analysis:** Sales by Region, Top 10 States by Profit, and Top 10 Cities by Revenue.
5. **Customer Segment Analysis:** Sales by Customer Segment, Profit by Customer Segment, and Orders by Ship Mode donut chart.

## Setup & Usage
1. Clone this repository:
   ```bash
   git clone [https://github.com/durgeshlekkala02-sketch/Retail_Orders_Analytics.git](https://github.com/durgeshlekkala02-sketch/Retail_Orders_Analytics.git)