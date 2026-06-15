import streamlit as st
import pandas as pd
import sqlite3

from database import (
    create_database,
    insert_expense
)

from prediction import predict_expense


# Create Database
create_database()


# Page Setting
st.set_page_config(
    page_title="Smart Expense Tracker",
    layout="wide"
)


st.markdown(
    """
    <h1 style='text-align:center; color:#1E3A8A;'>
    💰 Smart Expense Tracker
    </h1>

    <h4 style='text-align:center; color:gray;'>
    Python | SQL | Machine Learning | Power BI
    </h4>

    <hr>
    """,
    unsafe_allow_html=True
)


st.sidebar.markdown(
    """
    <h2 style='color:#1E3A8A;'>
    💵 Expense App
    </h2>
    """,
    unsafe_allow_html=True
)


menu = st.sidebar.radio(

    "Navigation",

    [
        "➕ Add Expense",
        "📊 Analysis",
        "⚠ Budget Alert",
        "🤖 Prediction"
    ]

)
st.markdown(
"""
<style>


[data-testid="stSidebar"] {

    background-color: #E8F0FE;

}


[data-testid="stSidebar"] label {

    font-size:18px;

}


.stButton button {

    background-color:#2563EB;
    color:white;
    border-radius:10px;
    height:45px;
    width:200px;

}


div[data-testid="stMetric"] {

    background-color:white;
    padding:20px;
    border-radius:15px;
    box-shadow:0px 4px 10px #ddd;

}


</style>

""",
unsafe_allow_html=True
)

# =========================
# ADD EXPENSE
# =========================


if menu == "➕ Add Expense":


    st.header("➕ Add New Expense")


    date = st.date_input(
        "Select Date"
    )


    category = st.selectbox(

        "Select Category",

        [
            "Food",
            "Travel",
            "Shopping",
            "Bills",
            "Medical",
            "Education",
            "Entertainment"
        ]

    )


    amount = st.number_input(

        "Enter Amount ₹",

        min_value=0

    )


    payment = st.selectbox(

        "Payment Mode",

        [
            "Cash",
            "UPI",
            "Card"
        ]

    )


    if st.button("Save Expense"):


        insert_expense(

            str(date),
            category,
            amount,
            payment

        )


        st.success(
            "✅ Expense Added Successfully"
        )



# =========================
# ANALYSIS
# =========================


elif menu == "📊 Analysis":


    st.header(
        "📊 Expense Analysis"
    )


    conn = sqlite3.connect(
        "expense.db"
    )


    df = pd.read_sql(

        "SELECT * FROM expenses",

        conn

    )


    conn.close()



    if len(df) == 0:


        st.warning(
            "No expense data available"
        )


    else:


        st.dataframe(df)



        total = df["amount"].sum()


        average = df["amount"].mean()


        transactions = len(df)



        col1, col2, col3 = st.columns(3)



        col1.metric(

            "Total Expense",

            f"₹ {total}"

        )


        col2.metric(

            "Average Expense",

            f"₹ {round(average,2)}"

        )


        col3.metric(

            "Transactions",

            transactions

        )



        st.subheader(
            "Category Wise Expense"
        )


        category_data = df.groupby(

            "category"

        )["amount"].sum()



        st.bar_chart(

            category_data

        )



        st.subheader(
            "Payment Mode Analysis"
        )


        payment_data = df.groupby(

            "payment_mode"

        )["amount"].sum()



        st.bar_chart(

            payment_data

        )



# =========================
# BUDGET ALERT
# =========================


elif menu == "⚠ Budget Alert":



    st.header(
        "⚠ Budget Management"
    )


    budget = st.number_input(

        "Enter Monthly Budget ₹",

        min_value=0

    )



    conn = sqlite3.connect(

        "expense.db"

    )


    df = pd.read_sql(

        "SELECT * FROM expenses",

        conn

    )


    conn.close()



    if len(df)>0:


        total = df["amount"].sum()



        if st.button(
            "Check Budget"
        ):


            if total > budget:


                st.error(

                    f"⚠ Budget Exceeded by ₹{total-budget}"

                )


            else:


                st.success(

                    "✅ You are within your budget"

                )



        highest = df.groupby(

            "category"

        )["amount"].sum().idxmax()



        st.info(

            f"💡 Highest Spending Category: {highest}"

        )



    else:


        st.warning(

            "No expense data found"

        )



# =========================
# ML PREDICTION
# =========================



elif menu == "🤖 Prediction":



    st.header(

        "🤖 AI Expense Prediction"

    )



    if st.button(

        "Predict Next Month Expense"

    ):



        result = predict_expense()



        st.success(

            f"Expected Next Month Expense: ₹ {result}"

        )