import streamlit as st
import pandas as pd
import sqlite3

from streamlit_option_menu import option_menu
from prediction import predict_expense

from database import (
    create_database,
    insert_expense
)


# =====================
# PAGE SETTINGS
# =====================

st.set_page_config(
    page_title="Smart Expense Tracker",
    layout="wide",
    initial_sidebar_state="expanded"
)


create_database()


# =====================
# THEME CSS
# =====================


st.markdown(
"""
<style>


/* MAIN BACKGROUND */
.stApp{

background:#F8FAFC;

}


/* SIDEBAR */
[data-testid="stSidebar"]{

background:#0F172A;

}


/* SIDEBAR TEXT */
[data-testid="stSidebar"] *{

color:white;

}


/* REMOVE DEFAULT MENU BOX */
.nav-link{

background:transparent !important;

}


/* HEADINGS */
h1,h2,h3{

color:#0F172A;

font-weight:bold;

}


/* BUTTON DESIGN */
.stButton button{

background:#2563EB;

color:white !important;

border:none;

border-radius:12px;

height:45px;

font-size:16px;

font-weight:bold;

}


/* BUTTON HOVER */
.stButton button:hover{

background:#1D4ED8;

}


/* METRIC CARDS */
div[data-testid="stMetric"]{

background:white;

padding:25px;

border-radius:18px;

box-shadow:
0px 5px 20px #CBD5E1;

}


/* ALERT BOX */
div[data-testid="stAlert"]{

border-radius:15px;

}


/* TABLE */
[data-testid="stDataFrame"]{

border-radius:15px;

}


</style>
""",
unsafe_allow_html=True
)



# =====================
# SIDEBAR MENU
# =====================


with st.sidebar:


    st.markdown(
    """
    <h2 style='text-align:center;color:white;'>
    💰 EXPENSE TRACKER
    </h2>

    <p style='text-align:center;color:#CBD5E1;'>
    Smart Finance Manager
    </p>

    <hr>
    """,
    unsafe_allow_html=True
    )



    menu = option_menu(


        menu_title=None,


        options=[

            "Add Expense",
            "Analysis",
            "Budget Alert",
            "Prediction"

        ],



        icons=[

            "plus-circle",
            "bar-chart",
            "wallet",
            "robot"

        ],



        default_index=0,



        styles={


        "container":{

        "padding":"5px",
        "background-color":"#0F172A"

        },


        "icon":{

        "color":"#38BDF8",
        "font-size":"20px"

        },


        "nav-link":{

        "font-size":"16px",
        "color":"white",
        "margin":"8px",
        "border-radius":"12px",
        "padding":"12px"

        },


        "nav-link-selected":{

        "background-color":"#2563EB",
        "font-weight":"bold"

        }


        }


    )



    st.markdown(
    """
    <hr>

    <p style='text-align:center;color:#CBD5E1;'>
    🚀 Python | SQL | ML | Power BI
    </p>

    """,
    unsafe_allow_html=True
    )



# =====================
# MAIN TITLE
# =====================


st.markdown(
"""
<h1 style='text-align:center'>
💰 Smart Expense Tracker
</h1>

<h4 style='text-align:center;color:gray'>
Python | SQL | Machine Learning | Power BI
</h4>

<hr>

""",
unsafe_allow_html=True
)



# =====================
# ADD EXPENSE
# =====================


if menu=="Add Expense":


    st.header(
        "➕ Add New Expense"
    )


    date=st.date_input(
        "Date"
    )


    category=st.selectbox(

    "Category",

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


    amount=st.number_input(

    "Amount ₹",

    min_value=0

    )


    payment=st.selectbox(

    "Payment Mode",

    [
    "Cash",
    "UPI",
    "Card"
    ]

    )


    if st.button(
        "Save Expense"
    ):


        insert_expense(

        str(date),
        category,
        amount,
        payment

        )


        st.success(
            "Expense Added Successfully ✅"
        )



# =====================
# ANALYSIS
# =====================


elif menu=="Analysis":


    st.header(
        "📊 Expense Analysis"
    )


    conn=sqlite3.connect(
        "expense.db"
    )


    df=pd.read_sql(

    "SELECT * FROM expenses",

    conn

    )


    conn.close()



    if len(df)==0:


        st.warning(
            "No Data Available"
        )


    else:


        col1,col2,col3=st.columns(3)


        col1.metric(

        "Total Expense",

        f"₹ {df['amount'].sum()}"

        )


        col2.metric(

        "Average Expense",

        f"₹ {round(df['amount'].mean(),2)}"

        )


        col3.metric(

        "Transactions",

        len(df)

        )



        st.subheader(
            "Expense Records"
        )


        st.dataframe(df)



        st.subheader(
            "Category Spending"
        )


        chart=df.groupby(

        "category"

        )["amount"].sum()



        st.bar_chart(chart)



# =====================
# BUDGET ALERT
# =====================



elif menu=="Budget Alert":


    st.header(
        "⚠ Budget Alert"
    )


    budget=st.number_input(

    "Monthly Budget ₹",

    min_value=0

    )


    conn=sqlite3.connect(
        "expense.db"
    )


    df=pd.read_sql(

    "SELECT * FROM expenses",

    conn

    )


    conn.close()



    if st.button(
        "Check Budget"
    ):


        total=df["amount"].sum()


        if total>budget:


            st.error(

            f"⚠ Budget exceeded by ₹{total-budget}"

            )


        else:


            st.success(

            "You are within budget ✅"

            )



    if len(df)>0:


        high=df.groupby(

        "category"

        )["amount"].sum().idxmax()


        st.info(

        f"💡 Highest Spending Category: {high}"

        )



# =====================
# AI PREDICTION
# =====================



elif menu=="Prediction":


    st.header(
        "🤖 AI Expense Prediction"
    )


    if st.button(

        "Predict Next Month Expense"

    ):


        result=predict_expense()


        st.success(

        f"Expected Next Month Expense: ₹ {result}"

        )