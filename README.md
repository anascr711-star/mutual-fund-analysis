# 📊 Mutual Fund Analysis Project (End-to-End Data Analytics)

---

## 🧾 Project Overview
This project is an end-to-end data analytics pipeline built on Mutual Fund NAV (Net Asset Value) data.  
It covers the complete workflow from data ingestion → cleaning → SQL modeling → exploratory data analysis (EDA) → insights generation.

The goal is to analyze mutual fund performance trends and build a structured analytics system using Python, SQL, and visualization tools.

---

## 🎯 Objectives
- Build a complete data pipeline from raw financial data to insights
- Analyze mutual fund NAV trends across multiple schemes
- Store structured data using SQLite database
- Perform exploratory data analysis (EDA)
- Generate insights using data visualization techniques

---

## 📂 Project Workflow

### 🔹 Day 1: Data Ingestion
- Loaded NAV data from multiple CSV files
- Fetched live NAV data using API (`mfapi.in`)
- Stored raw datasets in structured folder format
- Created initial project structure and GitHub repository

---

### 🔹 Day 2: Data Cleaning & SQL Modeling
- Cleaned NAV history data (date parsing, missing values, sorting)
- Standardized transaction and performance datasets
- Designed SQLite star schema:
  - fact_nav
  - fact_transactions
  - fact_performance
- Loaded cleaned datasets into SQLite using SQLAlchemy
- Verified data integrity and row counts

---

### 🔹 Day 3: Exploratory Data Analysis (EDA)
- Performed NAV trend analysis across schemes (2022–2026)
- Built monthly and yearly NAV trend visualizations
- Created correlation heatmaps for fund comparison
- Analyzed volatility and return distributions
- Generated moving averages and cumulative NAV growth
- Built 15+ charts using Plotly, Matplotlib, and Seaborn
- Documented 10 key insights from analysis

---

## 📊 Key Insights
- Mutual fund schemes show consistent long-term NAV growth
- Bluechip funds exhibit strong correlation in returns
- Volatility differs significantly across schemes
- Moving averages help smooth short-term market fluctuations
- Certain funds show higher stability and lower risk profiles

---

## 🧰 Tech Stack
- Python (Pandas, NumPy)
- Matplotlib & Seaborn
- Plotly (Interactive Visualizations)
- SQLite + SQLAlchemy
- Jupyter Notebook
- Git & GitHub

---

## 📁 Project Structure