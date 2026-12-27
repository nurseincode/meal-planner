
class Ingredient:
    """
    Represent an ingredient used in a meal.

    Each ingredient has a name, quantity and measurement unit.
    The class validates ingredient information and provides
    methods for updating its attributes.
    """

    def __init__(self, name, quantity, unit):
        """
        Initialise an Ingredient object.

        Args:
            name (str): The name of the ingredient.
            quantity (int or float): The ingredient quantity.
            unit (str): The measurement unit of the ingredient.

        Raises:
            ValueError: If any attribute contains invalid data.
        """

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
        """
        Update the ingredient's name.

        Args:
            new_name (str): The new ingredient name.

        Raises:
            ValueError: If the new name is empty or not a string.
        """

        if not isinstance(new_name, str) or not new_name.strip():
            raise ValueError("Ingredient name must be a non-empty string.")

        self.name = new_name.strip()

    def update_quantity(self, new_quantity):
        """
        Update the ingredient's quantity.

        Args:
            new_quantity (int or float): The new ingredient quantity.

        Raises:
            ValueError: If the quantity is not a positive number.
        """

        if not isinstance(new_quantity, (int, float)) or isinstance(new_quantity, bool):
            raise ValueError("Quantity must be a number.")

        if new_quantity <= 0:
            raise ValueError("Quantity must be greater than zero.")

        self.quantity = new_quantity

    def update_unit(self, new_unit):
        """
        Update the ingredient's measurement unit.

        Args:
            new_unit (str): The new measurement unit.

        Raises:
            ValueError: If the unit is empty or not a string.
        """

        if not isinstance(new_unit, str) or not new_unit.strip():
            raise ValueError("Unit must be a non-empty string.")

        self.unit = new_unit.strip()
