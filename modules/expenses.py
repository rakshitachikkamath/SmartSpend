
from database.db import get_connection
from decimal import Decimal


# Add a new expense
def add_expense(title, category, amount, date, notes):

    connection = get_connection()
    cursor = connection.cursor()

    query = """
    INSERT INTO transactions
    (title, category, amount, transaction_date, notes)
    VALUES (%s, %s, %s, %s, %s)
    """

    values = (
        title,
        category,
        Decimal(str(amount)),
        date,
        notes
    )

    cursor.execute(query, values)
    connection.commit()

    cursor.close()
    connection.close()


# Retrieve all expenses
def get_expenses():

    connection = get_connection()

    cursor = connection.cursor(dictionary=True)

    query = """
    SELECT id, title, category, amount,
           transaction_date, notes
    FROM transactions
    ORDER BY transaction_date DESC
    """

    cursor.execute(query)

    expenses = cursor.fetchall()

    cursor.close()
    connection.close()

    return expenses
 #Update an existing expense
def update_expense(expense_id, title, category, amount, date, notes):

    connection = get_connection()
    cursor = connection.cursor()

    query = """
    UPDATE transactions
    SET title=%s,
        category=%s,
        amount=%s,
        transaction_date=%s,
        notes=%s
    WHERE id=%s
    """

    values = (title, category, amount, date, notes, expense_id)

    cursor.execute(query, values)
    connection.commit()

    updated = cursor.rowcount

    cursor.close()
    connection.close()

    return updated


# Delete an expense
def delete_expense(expense_id):

    connection = get_connection()
    cursor = connection.cursor()

    query = "DELETE FROM transactions WHERE id=%s"

    cursor.execute(query, (expense_id,))
    connection.commit()

    deleted = cursor.rowcount

    cursor.close()
    connection.close()

    return deleted


# Search expenses by title
def search_expenses(keyword):

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    query = """
    SELECT * FROM transactions
    WHERE title LIKE %s
    ORDER BY transaction_date DESC
    """

    cursor.execute(query, ("%" + keyword + "%",))

    results = cursor.fetchall()

    cursor.close()
    connection.close()

    return results
