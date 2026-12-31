
from datetime import date, timedelta


class WeeklyMealPlan:
    """
    Represent a weekly meal plan running from Monday to Sunday.

    Each weekly plan has a unique identifier and a starting date.
    The class validates the plan information and calculates the
    ending date automatically.
    """

    def __init__(self, plan_id, start_date):
        """
        Initialise a WeeklyMealPlan object.

        Args:
            plan_id (int): The unique identifier of the weekly plan.
            start_date (date): The Monday on which the plan begins.

        Raises:
            ValueError: If the plan ID is invalid, the starting date
                is not a valid date object, or the starting date
                does not fall on a Monday.
        """

        # PLAN ID VALIDATION
        if not isinstance(plan_id, int) or isinstance(plan_id, bool) or plan_id <= 0:
            raise ValueError("Plan ID must be a positive integer.")

        # START DATE VALIDATION
        if not isinstance(start_date, date):
            raise ValueError("Start date must be a valid date.")

        # MONDAY VALIDATION
        if start_date.weekday() != 0:
            raise ValueError("Weekly meal plans must start on a Monday.")

        # ASSIGN ATTRIBUTES
        self.plan_id = plan_id
        self.start_date = start_date
        self.end_date = start_date + timedelta(days=6)

        # INITIALISE WEEKLY MEAL ENTRIES
        self.entries = {
            "Monday": {
                "Breakfast": None,
                "Lunch": None,
                "Dinner": None
            },
            "Tuesday": {
                "Breakfast": None,
                "Lunch": None,
                "Dinner": None
            },
            "Wednesday": {
                "Breakfast": None,
                "Lunch": None,
                "Dinner": None
            },
            "Thursday": {
                "Breakfast": None,
                "Lunch": None,
                "Dinner": None
            },
            "Friday": {
                "Breakfast": None,
                "Lunch": None,
                "Dinner": None
            },
            "Saturday": {
                "Breakfast": None,
                "Lunch": None,
                "Dinner": None
            },
            "Sunday": {
                "Breakfast": None,
                "Lunch": None,
                "Dinner": None
            }
        }

    def assign_meal(self, day, occasion, meal_id):
        """
        Assign a meal to a specific day and occasion.

        Args:
            day (str): The day of the week.
            occasion (str): The meal occasion.
            meal_id (int): The ID of the meal to assign.

        Raises:
            ValueError: If the day, occasion or meal ID is invalid.
        """

        # DAY VALIDATION
        if day not in self.entries:
            raise ValueError("Invalid day of the week.")

        # OCCASION VALIDATION
        if occasion not in self.entries[day]:
            raise ValueError("Invalid meal occasion.")

        # MEAL ID VALIDATION
        if not isinstance(meal_id, int) or isinstance(meal_id, bool) or meal_id <= 0:
            raise ValueError("Meal ID must be a positive integer.")

        # ASSIGN MEAL
        self.entries[day][occasion] = meal_id


    def remove_meal(self, day, occasion):
        """
        Remove an assigned meal from a specific day and occasion.

        Args:
            day (str): The day of the week.
            occasion (str): The meal occasion.

        Raises:
            ValueError: If the day or occasion is invalid.
        """

        # DAY VALIDATION
        if day not in self.entries:
            raise ValueError("Invalid day of the week.")

        # OCCASION VALIDATION
        if occasion not in self.entries[day]:
            raise ValueError("Invalid meal occasion.")

        # REMOVE MEAL
        self.entries[day][occasion] = None

