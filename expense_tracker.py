import pandas as pd
import sqlite3
import os
from datetime import datetime

csv_path = "data/bank_statement_sample.csv"
database_path = "database/expenses.db"

timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
excel_output_path = f"output/expense_report_{timestamp}.xlsx"

os.makedirs("database", exist_ok=True)
os.makedirs("output", exist_ok=True)

df = pd.read_csv(csv_path)

df["Date"] = pd.to_datetime(df["Date"])
df["Amount"] = pd.to_numeric(df["Amount"], errors="coerce")
df = df.dropna(subset=["Date", "Amount"])

df["Month"] = df["Date"].dt.to_period("M").astype(str)


def categorize_transaction(description):
    description = str(description).lower()

    if "swiggy" in description or "zomato" in description or "restaurant" in description:
        return "Food"
    elif "uber" in description or "ola" in description or "metro" in description:
        return "Transport"
    elif "netflix" in description or "spotify" in description or "movie" in description:
        return "Entertainment"
    elif "amazon" in description or "flipkart" in description or "myntra" in description:
        return "Shopping"
    elif "electricity" in description or "water" in description or "bill" in description:
        return "Bills"
    elif "salary" in description or "freelance" in description or "payment" in description:
        return "Income"
    else:
        return "Other"


df["Category"] = df["Description"].apply(categorize_transaction)
df["Transaction_Type"] = df["Amount"].apply(lambda x: "Income" if x > 0 else "Expense")

income = df[df["Amount"] > 0].groupby("Month")["Amount"].sum()
expenses = df[df["Amount"] < 0].groupby("Month")["Amount"].sum().abs()

monthly_summary = pd.DataFrame({
    "Total Income": income,
    "Total Expenses": expenses
}).fillna(0)

monthly_summary["Savings"] = monthly_summary["Total Income"] - monthly_summary["Total Expenses"]

conn = sqlite3.connect(database_path)

df.to_sql("transactions", conn, if_exists="replace", index=False)

category_query = """
SELECT 
    Category,
    SUM(ABS(Amount)) AS Total_Spent
FROM transactions
WHERE Amount < 0
GROUP BY Category
ORDER BY Total_Spent DESC;
"""

category_summary = pd.read_sql(category_query, conn)

monthly_category_query = """
SELECT 
    Month,
    Category,
    SUM(ABS(Amount)) AS Total_Spent
FROM transactions
WHERE Amount < 0
GROUP BY Month, Category
ORDER BY Month, Total_Spent DESC;
"""

monthly_category_summary = pd.read_sql(monthly_category_query, conn)

with pd.ExcelWriter(excel_output_path, engine="openpyxl") as writer:
    df.to_excel(writer, sheet_name="All Transactions", index=False)
    monthly_summary.to_excel(writer, sheet_name="Monthly Summary")
    category_summary.to_excel(writer, sheet_name="Category Summary", index=False)
    monthly_category_summary.to_excel(writer, sheet_name="Monthly Category", index=False)

conn.close()

print("Personal Expense Tracker completed successfully.")
print("Excel report created at:", excel_output_path)
