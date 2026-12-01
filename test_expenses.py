
from modules.expenses import (
    get_expenses,
    search_expenses,
    delete_expense
)

# Display all expenses
print("ALL EXPENSES")
print(get_expenses())

# Search for Lunch
print("\nSEARCH RESULTS")
print(search_expenses("Lunch"))

# Delete an expense (uncomment after checking its ID)
# print(delete_expense(1))
