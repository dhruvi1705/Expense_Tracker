import sqlite3
import pandas as pd
from sklearn.linear_model import LinearRegression


def predict_expense():

    conn = sqlite3.connect("expense.db")

    df = pd.read_sql(
        "SELECT * FROM expenses",
        conn
    )

    conn.close()


    if len(df) < 5:

        return "Need more expense data"


    df["date"] = pd.to_datetime(
        df["date"]
    )


    monthly = df.groupby(
        df["date"].dt.month
    )["amount"].sum()


    X = monthly.index.values.reshape(-1,1)

    y = monthly.values


    model = LinearRegression()

    model.fit(X,y)


    next_month = [
        [max(monthly.index)+1]
    ]


    result = model.predict(
        next_month
    )


    return round(result[0],2)