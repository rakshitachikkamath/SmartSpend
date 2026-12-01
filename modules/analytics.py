
from database.db import get_connection


# 1. Calculate total expenses
def get_total_expenses():

    connection = get_connection()
    cursor = connection.cursor()

    query = """
    SELECT SUM(amount)
    FROM transactions
    """

    cursor.execute(query)
    result = cursor.fetchone()[0]

    cursor.close()
    connection.close()

    return float(result or 0)


# 2. Category-wise expense analysis
def get_category_expenses():

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    query = """
    SELECT category, SUM(amount) AS total
    FROM transactions
    GROUP BY category
    ORDER BY total DESC
    """

    cursor.execute(query)
    results = cursor.fetchall()

    cursor.close()
    connection.close()

    return results


# 3. Monthly expense analysis
def get_monthly_expenses():

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    query = """
    SELECT
        DATE_FORMAT(transaction_date, '%Y-%m') AS month,
        SUM(amount) AS total
    FROM transactions
    GROUP BY DATE_FORMAT(transaction_date, '%Y-%m')
    ORDER BY month
    """

    cursor.execute(query)
    results = cursor.fetchall()

    cursor.close()
    connection.close()

    return results


# 4. Average expense
def get_average_expense():

    connection = get_connection()
    cursor = connection.cursor()

    query = """
    SELECT AVG(amount)
    FROM transactions
    """

    cursor.execute(query)
    result = cursor.fetchone()[0]

    cursor.close()
    connection.close()

    return float(result or 0)
