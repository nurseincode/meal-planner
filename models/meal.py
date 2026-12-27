
from models.ingredient import Ingredient


class Meal:
    """
    Represent a meal containing a collection of ingredients.

    Each meal has a unique identifier, name, list of Ingredient
    objects, preparation instructions and serving quantity.
    The class validates meal information and provides methods
    for managing ingredients and updating meal attributes.
    """

    def __init__(self, meal_id, name, ingredients, instructions, servings):
        """
        Initialise a Meal object.

        Args:
            meal_id (int): The unique identifier of the meal.
            name (str): The name of the meal.
            ingredients (list): A list of Ingredient objects.
            instructions (str): The meal preparation instructions.
            servings (int): The number of servings.

        Raises:
            ValueError: If any attribute contains invalid data.
        """

        if not isinstance(meal_id, int) or isinstance(meal_id, bool) or meal_id <= 0:
            raise ValueError("Meal ID must be greater than zero.")

        if not isinstance(name, str) or not name.strip():
            raise ValueError("Meal name cannot be empty.")

        if not isinstance(ingredients, list) or not ingredients:
            raise ValueError("Ingredients must be a non-empty list.")

        for ingredient in ingredients:
            if not isinstance(ingredient, Ingredient):
                raise ValueError("All items must be Ingredient objects.")

        if not isinstance(instructions, str) or not instructions.strip():
            raise ValueError("Instructions must be a non-empty string.")

        if not isinstance(servings, int) or isinstance(servings, bool) or servings <= 0:
            raise ValueError("Servings must be greater than zero.")

        self.id = meal_id
        self.name = name.strip()
        self.ingredients = ingredients
        self.instructions = instructions.strip()
        self.servings = servings

    def add_ingredient(self, ingredient):
        """
        Add an Ingredient object to the meal.

        Args:
            ingredient (Ingredient): The ingredient to add.

        Raises:
            ValueError: If the supplied object is not an Ingredient.
        """

        if not isinstance(ingredient, Ingredient):
            raise ValueError('Must be an ingredient object.')

        self.ingredients.append(ingredient)

    def remove_ingredient(self, ingredient):
        """
        Remove an Ingredient object from the meal.

        Args:
            ingredient (Ingredient): The ingredient to remove.

        Raises:
            ValueError: If the object is not an Ingredient,
                is not found in the meal, or its removal would
                leave the meal without any ingredients.
        """

        if not isinstance(ingredient, Ingredient):
            raise ValueError("Must be an Ingredient object.")

        if ingredient not in self.ingredients:
            raise ValueError("Ingredient not found in meal.")

        if len(self.ingredients) == 1:
            raise ValueError("A meal must contain at least one ingredient.")

        self.ingredients.remove(ingredient)

    def update_name(self, new_name):
        """
        Update the meal's name.

        Args:
            new_name (str): The new meal name.

        Raises:
            ValueError: If the new name is empty or not a string.
        """

        if not isinstance(new_name, str) or not new_name.strip():
            raise ValueError("Name must be a non-empty string.")

        self.name = new_name.strip()

    def update_instructions(self, new_instructions):
        """
        Update the meal's preparation instructions.

        Args:
            new_instructions (str): The new preparation instructions.

        Raises:
            ValueError: If the instructions are empty or not a string.
        """

        if not isinstance(new_instructions, str) or not new_instructions.strip():
            raise ValueError("Instructions must be a non-empty string.")

        self.instructions = new_instructions.strip()

    def update_servings(self, new_servings):
        """
        Update the number of servings for the meal.

        Args:
            new_servings (int): The new number of servings.

        Raises:
            ValueError: If the serving quantity is not a positive integer.
        """

        if not isinstance(new_servings, int) or isinstance(new_servings, bool):
            raise ValueError("Servings must be an integer.")

        if new_servings <= 0:
            raise ValueError("Servings must be greater than zero.")

        self.servings = new_servings
