
import streamlit as st
import pandas as pd
import plotly.express as px

from datetime import date
from modules.budget import (
    set_monthly_budget,
    get_budget_recommendation
)
from modules.expenses import add_expense, get_expenses
from modules.analytics import (
    get_total_expenses,
    get_category_expenses,
    get_monthly_expenses,
    get_average_expense
)

st.set_page_config(
    page_title="SmartSpend",
    page_icon="💰",
    layout="wide"
)

st.title("💰 SmartSpend")
st.caption("Smart Personal Expense Intelligence System")

# Sidebar
st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select Page",
    [
        "Dashboard",
        "Add Expense",
        "Transactions",
        "ML Predictions",
        "Budget Management"
    ]
)

# DASHBOARD
if page == "Dashboard":

    st.header("Expense Analytics Dashboard")

    total = get_total_expenses()
    average = get_average_expense()

    expenses = get_expenses()

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Expenses", f"₹{total:,.2f}")
    col2.metric("Average Expense", f"₹{average:,.2f}")
    col3.metric("Total Transactions", len(expenses))

    st.divider()

    category_data = get_category_expenses()
    monthly_data = get_monthly_expenses()

    left, right = st.columns(2)

    with left:

        st.subheader("Category-wise Spending")

        if category_data:

            category_df = pd.DataFrame(category_data)

            fig = px.pie(
                category_df,
                names="category",
                values="total",
                hole=0.4
            )

            st.plotly_chart(fig, use_container_width=True)

        else:
            st.info("No expense data available.")

    with right:

        st.subheader("Monthly Spending")

        if monthly_data:

            monthly_df = pd.DataFrame(monthly_data)

            fig = px.bar(
                monthly_df,
                x="month",
                y="total",
                labels={
                    "month": "Month",
                    "total": "Amount (₹)"
                },
                title="Monthly Expense Report"
            )

            st.plotly_chart(fig, use_container_width=True)

        else:
            st.info("No monthly data available.")


# ADD EXPENSE
elif page == "Add Expense":

    st.header("Add New Expense")

    with st.form("expense_form"):

        title = st.text_input("Expense Title")

        category = st.selectbox(
            "Category",
            [
                "Food",
                "Travel",
                "Shopping",
                "Entertainment",
                "Education",
                "Bills",
                "Healthcare",
                "Others"
            ]
        )

        amount = st.number_input(
            "Amount (₹)",
            min_value=0.01,
            value=100.0
        )

        transaction_date = st.date_input(
            "Transaction Date",
            value=date.today()
        )

        notes = st.text_area("Description")

        submit = st.form_submit_button("Save Expense")

        if submit:

            if not title.strip():

                st.error("Enter expense title.")

            else:

                try:

                    add_expense(
                        title.strip(),
                        category,
                        amount,
                        transaction_date,
                        notes.strip()
                    )

                    st.success("Expense saved successfully!")

                except Exception as error:

                    st.error(f"Error: {error}")


# TRANSACTIONS
elif page == "Transactions":

    st.header("Transaction History")

    expenses = get_expenses()

    if expenses:

        df = pd.DataFrame(expenses)

        df["amount"] = df["amount"].astype(float)

        keyword = st.text_input("Search by expense title")

        if keyword:

            df = df[
                df["title"].str.contains(
                    keyword,
                    case=False,
                    na=False
                )
            ]

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info("No transactions available.")

# BUDGET MANAGEMENT PAGE
elif page == "Budget Management":

    st.header("💰 Budget Management")

    st.write("Set and monitor your monthly spending budget.")

    budget_amount = st.number_input(
        "Enter Monthly Budget (₹)",
        min_value=1.0,
        value=15000.0,
        step=500.0
    )

    if st.button("Save Budget"):

        try:
            set_monthly_budget(budget_amount)

            st.success("Monthly budget saved successfully!")

        except Exception as error:
            st.error(f"Error: {error}")

    st.divider()

    st.subheader("Your Budget Summary")

    result = get_budget_recommendation()

    if result.get("status") == "No budget":

        st.info(result["message"])

    else:

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Monthly Budget",
            f"₹{result['budget']:,.2f}"
        )

        col2.metric(
            "Amount Spent",
            f"₹{result['spending']:,.2f}"
        )

        col3.metric(
            "Remaining",
            f"₹{result['remaining']:,.2f}"
        )

        st.subheader("Budget Utilization")

        st.progress(
            min(result["percentage"] / 100, 1.0)
        )

        st.write(
            f"{result['percentage']}% of your budget used"
        )

        if result["percentage"] >= 100:
            st.error(result["message"])

        elif result["percentage"] >= 80:
            st.warning(result["message"])

        else:
            st.success(result["message"])
