import sqlite3
import pandas as pd


def generate_insights():

    conn = sqlite3.connect("expense.db")

    df = pd.read_sql("SELECT * FROM expenses", conn)

    conn.close()

    if len(df) == 0:

        return ["No expense data available"]

    insights = []

    total = df["amount"].sum()

    avg = df["amount"].mean()

    highest = df.groupby("category")["amount"].sum().idxmax()

    highest_amount = df.groupby("category")["amount"].sum().max()

    insights.append(f"💰 Total Expense: ₹{total}")

    insights.append(f"📊 Average Spending: ₹{round(avg,2)}")

    insights.append(f"🔥 Highest Spending Category: {highest} ₹{highest_amount}")

    if highest_amount > total * 0.4:

        insights.append(f"⚠ You spend too much on {highest}. Try reducing it.")

    else:

        insights.append("✅ Your spending looks balanced")

    saving = total * 0.20

    insights.append(f"💡 Possible Monthly Saving: ₹{round(saving,2)}")

    return insights
