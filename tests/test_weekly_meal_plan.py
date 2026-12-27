from datetime import date
from models.weekly_meal_plan import WeeklyMealPlan

# Test creating a weekly meal plan
plan = WeeklyMealPlan(1, date(2026, 12, 28))

print("Plan ID:", plan.plan_id)
print("Start date:", plan.start_date)
print("End date:", plan.end_date)