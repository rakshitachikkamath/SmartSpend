from modules.budget import (
    set_monthly_budget,
    get_budget_recommendation
)

# Set monthly budget
set_monthly_budget(15000)

# Get recommendation
result = get_budget_recommendation()

print("BUDGET ANALYSIS")
print("-------------------")

for key, value in result.items():
    print(key, ":", value)