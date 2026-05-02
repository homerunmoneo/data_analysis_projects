import pandas as pd
import sqlite3
import os
from datetime import datetime

csv_path = "data/stock_data.csv"
database_path = "database/stocks.db"

timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
excel_output_path = f"output/stock_report_{timestamp}.xlsx"


os.makedirs("database", exist_ok=True)
os.makedirs("output", exist_ok=True)

df = pd.read_csv(csv_path)

# Your TSLA CSV date format is like 23-03-2021, so dayfirst=True is needed
df["Date"] = pd.to_datetime(df["Date"], dayfirst=True)

# Your CSV does not have "Adj Close", so remove it from the list
numeric_columns = ["Open", "High", "Low", "Close", "Volume"]

for column in numeric_columns:
    df[column] = pd.to_numeric(df[column], errors="coerce")

df = df.dropna()

highest_close = df["Close"].max()
lowest_close = df["Close"].min()
average_close = df["Close"].mean()

summary = pd.DataFrame({
    "Metric": [
        "Highest Closing Price",
        "Lowest Closing Price",
        "Average Closing Price"
    ],
    "Value": [
        highest_close,
        lowest_close,
        round(average_close, 2)
    ]
})

df["Daily Change"] = df["Close"] - df["Open"]
df["Daily Change Percent"] = ((df["Close"] - df["Open"]) / df["Open"]) * 100
df["Daily Change Percent"] = df["Daily Change Percent"].round(2)

conn = sqlite3.connect(database_path)

df.to_sql("stock_prices", conn, if_exists="replace", index=False)

best_days_query = """
SELECT 
    Date,
    Open,
    Close,
    "Daily Change",
    "Daily Change Percent"
FROM stock_prices
ORDER BY "Daily Change Percent" DESC
LIMIT 5;
"""

best_days = pd.read_sql(best_days_query, conn)

worst_days_query = """
SELECT 
    Date,
    Open,
    Close,
    "Daily Change",
    "Daily Change Percent"
FROM stock_prices
ORDER BY "Daily Change Percent" ASC
LIMIT 5;
"""

worst_days = pd.read_sql(worst_days_query, conn)

with pd.ExcelWriter(excel_output_path, engine="openpyxl") as writer:
    df.to_excel(writer, sheet_name="Stock Data", index=False)
    summary.to_excel(writer, sheet_name="Summary", index=False)
    best_days.to_excel(writer, sheet_name="Best Days", index=False)
    worst_days.to_excel(writer, sheet_name="Worst Days", index=False)

conn.close()

print("Historical Stock Price Viewer completed successfully.")
print("Excel report created at:", excel_output_path)
