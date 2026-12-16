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
        self.name = name
        self.ingredients = ingredients
        self.instructions = instructions
        self.servings = servings

    def add_ingredient(self, ingredient):
        self.ingredients.append(ingredient)

    def remove_ingredient(self, ingredient):
        self.ingredients.remove(ingredient)

    def update_name(self, new_name):
        self.name = new_name

    def update_instructions(self, new_instructions):
            self.instructions = new_instructions

    def update_servings(self, new_servings):
            self.servings = new_servings

   

    


    

    
        
    