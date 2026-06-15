import sqlite3
import pandas as pd


conn = sqlite3.connect(
    "expense.db"
)


df = pd.read_sql_query(
    "SELECT * FROM expenses",
    conn
)


df.to_csv(
    "expense_data.csv",
    index=False
)


print(
    "CSV Created For Power BI"
)


conn.close()