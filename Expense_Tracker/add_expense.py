import sqlite3

conn = sqlite3.connect("expense.db")

cursor = conn.cursor()


date = input("Enter Date (YYYY-MM-DD): ")
category = input("Enter Category: ")
amount = float(input("Enter Amount: "))
payment = input("Payment Mode: ")


cursor.execute("""
INSERT INTO expenses
(date, category, amount, payment_mode)
VALUES(?,?,?,?)
""",
(date, category, amount, payment))


conn.commit()
conn.close()


print("Expense Added Successfully")