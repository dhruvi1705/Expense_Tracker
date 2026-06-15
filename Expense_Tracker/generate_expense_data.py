import pandas as pd
import random
from datetime import datetime, timedelta


categories = [
    "Food",
    "Travel",
    "Shopping",
    "Bills",
    "Education",
    "Medical",
    "Entertainment"
]


payment = [
    "Cash",
    "UPI",
    "Card"
]


data = []


for i in range(500):

    date = datetime(2026,1,1) + timedelta(
        days=random.randint(0,180)
    )

    category = random.choice(categories)

    amount = random.randint(
        100,5000
    )

    pay = random.choice(payment)


    data.append(
        [
            date,
            category,
            amount,
            pay
        ]
    )


df = pd.DataFrame(
    data,
    columns=[
        "Date",
        "Category",
        "Amount",
        "Payment_Mode"
    ]
)


df.to_csv(
    "expense_powerbi.csv",
    index=False
)


print("Power BI Data Created")