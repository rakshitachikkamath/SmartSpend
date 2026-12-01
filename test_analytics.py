
from modules.analytics import (
    get_total_expenses,
    get_category_expenses,
    get_monthly_expenses,
    get_average_expense
)

print("TOTAL EXPENSES:")
print(get_total_expenses())

print("\nCATEGORY-WISE EXPENSES:")
print(get_category_expenses())

print("\nMONTHLY EXPENSES:")
print(get_monthly_expenses())

print("\nAVERAGE EXPENSE:")
print(get_average_expense())
