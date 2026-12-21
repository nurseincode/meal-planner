from models.ingredient import Ingredient

class Meal:
    def __init__(self, meal_id, name, ingredients, instructions, servings):
        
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
        if not isinstance(ingredient, Ingredient):
            raise ValueError('Must be an ingredient object.')

    
        self.ingredients.append(ingredient)


    def remove_ingredient(self, ingredient):
        if not isinstance(ingredient, Ingredient):
            raise ValueError("Must be an Ingredient object.")

        if ingredient not in self.ingredients:
            raise ValueError("Ingredient not found in meal.")

        if len(self.ingredients) == 1:
            raise ValueError("A meal must contain at least one ingredient.")

        self.ingredients.remove(ingredient)


    def update_name(self, new_name):
        if not isinstance(new_name, str) or not new_name.strip():
            raise ValueError("Name must be a non-empty string.")

        self.name = new_name.strip()


    def update_instructions(self, new_instructions):
        if not isinstance(new_instructions, str) or not new_instructions.strip():
            raise ValueError("Instructions must be a non-empty string.")

        self.instructions = new_instructions.strip()


    def update_servings(self, new_servings):
        if not isinstance(new_servings, int) or isinstance(new_servings, bool):
            raise ValueError("Servings must be an integer.")

        if new_servings <= 0:
            raise ValueError("Servings must be greater than zero.")

        self.servings = new_servings

   

    


    

    
        
    