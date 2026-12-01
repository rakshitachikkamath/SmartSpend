
import streamlit as st
import pandas as pd
import plotly.express as px

from datetime import date

from modules.budget import (
    set_monthly_budget,
    get_budget_recommendation
)

from modules.expenses import (
    add_expense,
    get_expenses
)

from modules.analytics import (
    get_total_expenses,
    get_category_expenses,
    get_monthly_expenses,
    get_average_expense
)

from modules.ml_models import (
    predict_next_month,
    detect_anomalies,
    evaluate_prediction_model
)


# PAGE CONFIGURATION
st.set_page_config(
    page_title="SmartSpend",
    page_icon="💰",
    layout="wide"
)

st.title("💰 SmartSpend")
st.caption("Smart Personal Expense Intelligence System")


# SIDEBAR NAVIGATION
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


# 1. DASHBOARD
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

            st.plotly_chart(
                fig,
                width="stretch"
            )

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

            st.plotly_chart(
                fig,
                width="stretch"
            )

        else:
            st.info("No monthly data available.")


# 2. ADD EXPENSE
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


# 3. TRANSACTIONS
elif page == "Transactions":

    st.header("Transaction History")

    expenses = get_expenses()

    if expenses:

        df = pd.DataFrame(expenses)

        df["amount"] = df["amount"].astype(float)

        keyword = st.text_input(
            "Search by expense title"
        )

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
            width="stretch",
            hide_index=True
        )

    else:

        st.info("No transactions available.")


# 4. ML PREDICTIONS

# 4. ML PREDICTIONS
elif page == "ML Predictions":

    st.header("🤖 Machine Learning Predictions")

    st.write(
        "Analyze your spending patterns using machine learning."
    )

    st.divider()

    # MONTHLY EXPENSE PREDICTION
    st.subheader("📈 Next Month Expense Prediction")

    try:

        prediction, error_message = predict_next_month()

        if error_message:

            st.info(error_message)

        elif prediction is not None:

            st.metric(
                "Predicted Next Month Expense",
                f"₹{prediction:,.2f}"
            )

    except Exception as error:

        st.error(f"Prediction error: {error}")

    st.divider()

    # UNUSUAL EXPENSE DETECTION
    st.subheader("🔍 Unusual Expense Detection")

    try:

        anomalies, error_message = detect_anomalies()

        if error_message:

            st.info(error_message)

        elif anomalies is not None and not anomalies.empty:

            st.warning(
                f"{len(anomalies)} unusual expense(s) detected."
            )

            st.dataframe(
                anomalies,
                width="stretch",
                hide_index=True
            )

        else:

            st.success("No unusual expenses detected.")

    except Exception as error:

        st.error(f"Anomaly detection error: {error}")

    st.divider()

    # MODEL EVALUATION
    st.subheader("📊 Prediction Model Evaluation")

    try:

        mae, error_message = evaluate_prediction_model()

        if error_message:

            st.info(error_message)

        elif mae is not None:

            st.metric(
                "Mean Absolute Error (MAE)",
                f"₹{mae:,.2f}"
            )

            st.caption(
                "MAE represents the average absolute prediction error. "
                "Lower values indicate better predictions."
            )

    except Exception as error:

        st.error(f"Model evaluation error: {error}")
