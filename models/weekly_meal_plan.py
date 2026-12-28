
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
