# 💰 Smart Expense Tracker

A modern **Expense Tracking and Financial Analysis System** built using **Python, SQLite, Streamlit, Machine Learning, and Power BI**. The application helps users manage their daily expenses, analyze spending habits, predict future expenses, and gain financial insights through an interactive dashboard.

---

## 📌 Features

- ➕ Add and manage daily expenses
- 📊 Expense analysis dashboard
- 💳 Budget monitoring and alerts
- 🤖 AI-based expense prediction
- 💡 Smart financial insights
- 🗄️ SQLite database for data storage
- 📈 Power BI dashboard for advanced visualization
- 🎨 Modern Streamlit user interface

---

## 🛠️ Technologies Used

- Python 3.x
- Streamlit
- SQLite
- Pandas
- Scikit-learn
- Matplotlib
- Power BI
- streamlit-option-menu

---

## 📂 Project Structure

```text
Expense_Tracker/
│
├── app.py
├── database.py
├── prediction.py
├── insights.py
├── analysis.py
├── add_expense.py
├── export_powerbi.py
├── generate_expense_data.py
├── expense.db
├── expense_powerbi.csv
├── Smart_Expense_Analytics_Dashboard.pbix
├── requirements.txt
└── README.md
```

---

## 🚀 Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/Expense_Tracker.git
```

### 2. Open the project

```bash
cd Expense_Tracker
```

### 3. Install dependencies

```bash
py -m pip install -r requirements.txt
```

Or install manually:

```bash
py -m pip install streamlit pandas matplotlib scikit-learn streamlit-option-menu
```

---

## ▶️ Run the Application

```bash
py -m streamlit run app.py
```

The application will open in your default browser.

---

## 🗃️ Database

The project uses **SQLite**.

Database file:

```text
expense.db
```

Table:

```text
expenses
```

Fields:

| Field        | Type    |
| ------------ | ------- |
| id           | Integer |
| date         | Text    |
| category     | Text    |
| amount       | Real    |
| payment_mode | Text    |

---

## 📊 Power BI Dashboard

The project includes a Power BI dashboard that provides:

- Total Expense
- Average Expense
- Transaction Count
- Category-wise Spending
- Payment Mode Analysis
- Monthly Expense Trend
- Interactive Filters

CSV exported from Python:

```text
expense_powerbi.csv
```

---

## 🤖 Machine Learning

The application uses **Linear Regression** to estimate the next month's expected expense based on historical spending.

Output example:

```text
Expected Next Month Expense:
₹24,500
```

---

## 💡 Smart Insights

The application automatically generates financial insights such as:

- Highest spending category
- Total spending
- Average spending
- Budget suggestions
- Estimated savings

---

## 📷 Application Modules

### ➕ Add Expense

Add new expense records with:

- Date
- Category
- Amount
- Payment Mode

### 📊 Analysis

Displays:

- Expense table
- Total expense
- Average expense
- Category analysis

### 💳 Budget Alert

Checks whether the user's spending exceeds the specified monthly budget.

### 🤖 Prediction

Predicts future expenses using Machine Learning.

### 💡 Smart Insights

Provides recommendations and spending summaries based on recorded expenses.

---

## 🎯 Future Enhancements

- User Login & Authentication
- Income Management
- Receipt Upload (OCR)
- Email Notifications
- PDF Report Generation
- Cloud Database Integration
- Multi-user Support
- Mobile Application

---

## 👨‍💻 Developed By

**Dhruvi Khatri**

Final Year B.Tech Student

---

## 📄 License

This project is developed for educational and academic purposes.
