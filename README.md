# Basic Data Analysis Projects

This repository contains two beginner-friendly data analysis projects built using Python, SQL, SQLite, CSV handling, and MS Excel.

## Projects Included

1. Personal Expense Tracker
2. Historical Stock Price Viewer



## 1. Personal Expense Tracker

### Overview
This project analyzes personal bank transaction data from a CSV file. It categorizes expenses, calculates monthly income and expenses, stores the data in SQLite, and exports the analysis to Excel.

### Features
- Reads bank statement CSV files
- Cleans transaction data
- Categorizes expenses into Food, Transport, Entertainment, Shopping, Bills, and Other
- Calculates monthly income, expenses, and savings
- Stores transaction data in SQLite database
- Uses SQL queries for category-wise spending analysis
- Exports final report to Excel

### Tools Used
- Python
- Pandas
- SQLite
- SQL
- MS Excel
- CSV Handling

### Output
The project generates an Excel report containing:
- All Transactions
- Monthly Summary
- Category Summary
- Monthly Category Summary



## 2. Historical Stock Price Viewer

### Overview
This project analyzes historical stock price data from a CSV file. It calculates important closing price statistics and identifies the top 5 best and worst performing trading days using SQL.

### Features
- Reads historical stock data from CSV
- Calculates highest, lowest, and average closing prices
- Calculates daily price change and percentage change
- Stores stock data in SQLite database
- Uses SQL queries to find best and worst performing days
- Exports final report to Excel

### Tools Used
- Python
- Pandas
- SQLite
- SQL
- MS Excel
- CSV Handling

### Output
The project generates an Excel report containing:
- Stock Data
- Summary
- Best Days
- Worst Days



## How to Run

Install dependencies:

```bash
pip install -r requirements.txt