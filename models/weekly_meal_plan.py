from datetime import date, timedelta

class WeeklyMealPlan:
    def __init__(self, plan_id, start_date):
    
        
        if not isinstance(plan_id, int) or isinstance(plan_id, bool) or plan_id <=0:
            raise ValueError("Plan ID must be a positive integer.")

        if not isinstance(start_date, date):
            raise ValueError("Start date must be a valid date.")

        if start_date.weekday() !=0:
            raise ValueError("Weekly meal plans must start on a Monday.")
    


        self.plan_id = plan_id
        self.start_date = start_date
        self.end_date = start_date + timedelta(days=6)


