class Ingredient:
       """
    Represent an ingredient used in a meal.

    Each ingredient has a name, quantity and measurement unit.
    The class validates ingredient information and provides
    methods for updating its attributes.
    """
    
    def __init__(self, name, quantity, unit):

        if not isinstance(name, str) or not name.strip():
            raise ValueError("Ingredient name must be a non-empty string.")

        if not isinstance(quantity, (int, float)) or isinstance(quantity, bool) or quantity <= 0:
            raise ValueError("Quantity must be a positive number.")

        if not isinstance(unit, str) or not unit.strip():
            raise ValueError("Unit must be a non-empty string.")

    
        self.name = name.strip()
        self.quantity = quantity
        self.unit = unit.strip()


    def update_name(self, new_name):
        if not isinstance(new_name, str) or not new_name.strip():
            raise ValueError("Ingredient name must be a non-empty string.")

        self.name = new_name.strip()

    def update_quantity(self, new_quantity):
        if not isinstance(new_quantity, (int, float)) or isinstance(new_quantity, bool):
            raise ValueError("Quantity must be a number.")

        if new_quantity <= 0:
            raise ValueError("Quantity must be greater than zero.")

        self.quantity = new_quantity

    def update_unit(self, new_unit):
        if not isinstance(new_unit, str) or not new_unit.strip():
            raise ValueError("Unit must be a non-empty string.")

        self.unit = new_unit.strip()
