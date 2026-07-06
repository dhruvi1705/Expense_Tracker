import sqlite3


def create_database():

    conn = sqlite3.connect("expense.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS expenses(

        id INTEGER PRIMARY KEY AUTOINCREMENT,
        date TEXT,
        category TEXT,
        amount REAL,
        payment_mode TEXT

    )
    """)

    conn.commit()
    conn.close()


def insert_expense(date, category, amount, payment):

    conn = sqlite3.connect("expense.db")
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO expenses
        (date, category, amount, payment_mode)

        VALUES (?,?,?,?)
        """,
        (date, category, amount, payment),
    )

    conn.commit()
    conn.close()
