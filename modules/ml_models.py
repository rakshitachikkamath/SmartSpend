
import pandas as pd
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import LeaveOneOut, cross_val_predict

from sklearn.linear_model import LinearRegression
from sklearn.ensemble import IsolationForest

from modules.expenses import get_expenses


# 1. Predict next month's expenses
def predict_next_month():

    expenses = get_expenses()

    if not expenses:
        return None, "No expense records available."

    df = pd.DataFrame(expenses)

    df["transaction_date"] = pd.to_datetime(
        df["transaction_date"]
    )

    # Calculate monthly spending
    monthly = (
        df.groupby(
            df["transaction_date"].dt.to_period("M")
        )["amount"]
        .sum()
        .reset_index()
    )

    monthly.columns = ["month", "total"]

    monthly = monthly.sort_values("month")

    # At least two months of data are needed
    if len(monthly) < 2:
        return None, (
            "Add expenses across at least two different "
            "months to train the prediction model."
        )

    # Convert months into numerical values
    X = pd.DataFrame({
        "month_number": range(len(monthly))
    })

    y = monthly["total"].astype(float)

    # Train model
    model = LinearRegression()
    model.fit(X, y)

    # Predict next month
    next_month = pd.DataFrame({
        "month_number": [len(monthly)]
    })

    prediction = model.predict(next_month)[0]

    return max(0, round(float(prediction), 2)), None


# 2. Detect unusual expenses
def detect_anomalies():

    expenses = get_expenses()

    if len(expenses) < 5:
        return None, (
            "At least five expense records are required "
            "for anomaly detection."
        )

    df = pd.DataFrame(expenses)

    # Use transaction amount as the initial feature
    X = df[["amount"]].astype(float)

    # Train Isolation Forest
    model = IsolationForest(
        contamination="auto",
        random_state=42
    )

    df["anomaly"] = model.fit_predict(X)

    # -1 means unusual, 1 means normal
    unusual = df[df["anomaly"] == -1]

    return unusual, None
# Evaluate monthly expense prediction
def evaluate_prediction_model():

    expenses = get_expenses()

    if not expenses:
        return None, "No expense records available."

    df = pd.DataFrame(expenses)

    df["transaction_date"] = pd.to_datetime(
        df["transaction_date"]
    )

    monthly = (
        df.groupby(
            df["transaction_date"].dt.to_period("M")
        )["amount"]
        .sum()
        .reset_index()
    )

    if len(monthly) < 3:
        return None, "At least three months of data are required."

    X = pd.DataFrame({
        "month_number": range(len(monthly))
    })

    y = monthly["amount"].astype(float)

    model = LinearRegression()

    # Leave-one-out cross-validation
    predictions = cross_val_predict(
        model,
        X,
        y,
        cv=LeaveOneOut()
    )

    mae = mean_absolute_error(y, predictions)

    return round(float(mae), 2), None
