import sqlite3
import pandas as pd
import matplotlib.pyplot as plt


conn = sqlite3.connect("expense.db")


df = pd.read_sql_query(
    "SELECT * FROM expenses",
    conn
)


print("\nAll Expenses")
print(df)



print("\nTotal Expense:")

total = df["amount"].sum()

print("₹", total)



print("\nCategory Wise Spending")

category = df.groupby(
    "category"
)["amount"].sum()


print(category)



category.plot(
    kind="bar"
)


plt.title(
    "Expense Category Analysis"
)

plt.xlabel("Category")
plt.ylabel("Amount")


plt.show()


conn.close()
