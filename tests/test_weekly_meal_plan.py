
"""
Test the WeeklyMealPlan model.

Verify weekly meal plan creation, date calculation,
initial meal entries, meal assignment and input validation.
"""

from datetime import date
from models.weekly_meal_plan import WeeklyMealPlan



# 1. TEST WEEKLY MEAL PLAN CREATION


plan = WeeklyMealPlan(1, date(2026, 12, 28))

print("Plan ID:", plan.plan_id)
print("Start date:", plan.start_date)
print("End date:", plan.end_date)



# 2. TEST INITIAL WEEKLY MEAL ENTRIES


print("\nInitial weekly meal entries:")

for day, occasions in plan.entries.items():
    print(f"\n{day}:")

    for occasion, meal_id in occasions.items():
        print(f"{occasion}: {meal_id}")



# 3. TEST SUCCESSFUL MEAL ASSIGNMENT


plan.assign_meal("Monday", "Dinner", 1)

print("\nMonday's entries after assigning a meal:")
print(plan.entries["Monday"])



# 4. TEST INVALID DAYS


try:
    plan.assign_meal("Mondey", "Dinner", 1)
except ValueError as error:
    print("\nInvalid day validation:", error)


# 5. TEST INVALID OCCASIONS


try:
    plan.assign_meal("Monday", "Brunch", 1)
except ValueError as error:
    print("\nInvalid occasion validation:", error)


# 6. TEST INVALID MEAL IDs


# Incorrect data type
try:
    plan.assign_meal("Monday", "Dinner", "one")
except ValueError as error:
    print("\nMeal ID data type validation:", error)


# Boolean value
try:
    plan.assign_meal("Monday", "Dinner", True)
except ValueError as error:
    print("\nBoolean meal ID validation:", error)


# Zero
try:
    plan.assign_meal("Monday", "Dinner", 0)
except ValueError as error:
    print("\nZero meal ID validation:", error)


# Negative number
try:
    plan.assign_meal("Monday", "Dinner", -1)
except ValueError as error:
    print("\nNegative meal ID validation:", error)
