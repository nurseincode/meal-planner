
"""
Test the WeeklyMealPlan model.

Verify weekly meal plan creation, plan ID validation,
starting date validation and Monday-to-Sunday date calculation.
"""

from datetime import date
from models.weekly_meal_plan import WeeklyMealPlan



# 1. Test creating a WeeklyMealPlan object


plan = WeeklyMealPlan(1, date(2026, 12, 28))

print("Plan ID:", plan.plan_id)
print("Start date:", plan.start_date)
print("End date:", plan.end_date)



# 2. Constructor validation tests



# PLAN ID VALIDATION

# 1. Test incorrect plan ID data type
try:
    WeeklyMealPlan('checks', date(2026, 12, 28))
except ValueError as error:
    print('\nPlan ID data type validation:', error)


# 2. Test Boolean plan ID
try:
    WeeklyMealPlan(True, date(2026, 12, 28))
except ValueError as error:
    print('\nBoolean plan ID validation:', error)


# 3. Test zero plan ID
try:
    WeeklyMealPlan(0, date(2026, 12, 28))
except ValueError as error:
    print('\nZero plan ID validation:', error)


# 4. Test negative plan ID
try:
    WeeklyMealPlan(-1, date(2026, 12, 28))
except ValueError as error:
    print('\nNegative plan ID validation:', error)


# START DATE VALIDATION

# 5. Test incorrect start date data type
try:
    WeeklyMealPlan(1, '2026-12-28')
except ValueError as error:
    print('\nStart date data type validation:', error)


# MONDAY VALIDATION

# 6. Test start date that is not a Monday
try:
    WeeklyMealPlan(1, date(2026, 12, 29))
except ValueError as error:
    print('\nMonday validation:', error)

# Test initial weekly meal entries

print('\nWeekly meal entries:')

for day, occasions in plan.entries.items():
    print(f'\n{day}:')

    for occasion, meal_id in occasions.items():
        print(f'{occasion}: {meal_id}')

