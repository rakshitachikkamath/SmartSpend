
from database.db import get_connection
from datetime import date
import calendar


# Set monthly budget
def set_monthly_budget(amount):

    current_month = date.today().replace(day=1)

    connection = get_connection()
    cursor = connection.cursor()

    query = """
    INSERT INTO monthly_budgets
    (budget_month, budget_amount)
    VALUES (%s, %s)
    ON DUPLICATE KEY UPDATE
    budget_amount = VALUES(budget_amount)
    """

    cursor.execute(query, (current_month, amount))

    connection.commit()
    cursor.close()
    connection.close()


# Get current month's budget
def get_monthly_budget():

    current_month = date.today().replace(day=1)

    connection = get_connection()
    cursor = connection.cursor()

    query = """
    SELECT budget_amount
    FROM monthly_budgets
    WHERE budget_month = %s
    """

    cursor.execute(query, (current_month,))
    result = cursor.fetchone()

    cursor.close()
    connection.close()

    return float(result[0]) if result else None


# Calculate current month's spending
def get_current_month_spending():

    today = date.today()
    start_date = today.replace(day=1)

    if today.month == 12:
        next_month = date(today.year + 1, 1, 1)
    else:
        next_month = date(today.year, today.month + 1, 1)

    connection = get_connection()
    cursor = connection.cursor()

    query = """
    SELECT SUM(amount)
    FROM transactions
    WHERE transaction_date >= %s
    AND transaction_date < %s
    """

    cursor.execute(query, (start_date, next_month))
    result = cursor.fetchone()[0]

    cursor.close()
    connection.close()

    return float(result or 0)


# Generate budget recommendation

def get_budget_recommendation():
    budget = get_monthly_budget()
    spending = get_current_month_spending()

    if budget is None:
        return {
            "status": "No budget",
            "message": "Please set your monthly budget."
        }

    percentage = (spending / budget) * 100

    if percentage >= 100:
        message = "You have exceeded your monthly budget!"
    elif percentage >= 80:
        message = "Warning! You have used most of your budget."
    elif percentage >= 50:
        message = "You have used more than half your budget."
    else:
        message = "Your spending is within the budget."

    return {
        "status": "success",
        "budget": budget,
        "spending": spending,
        "remaining": budget - spending,
        "percentage": round(percentage, 2),
        "message": message
    }
