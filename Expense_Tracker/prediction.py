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


    if len(df) < 2:

        return "Add minimum 2 expenses"


    df["date"] = pd.to_datetime(
        df["date"]
    )


    monthly = df.groupby(

        df["date"].dt.month

    )["amount"].sum()


    if len(monthly) < 2:

        return monthly.sum()


    X = monthly.index.values.reshape(-1,1)

    y = monthly.values


    model = LinearRegression()

    model.fit(X,y)


    next_month = [[

        max(monthly.index)+1

    ]]


    prediction = model.predict(
        next_month
    )


    return round(
        prediction[0],
        2
    )