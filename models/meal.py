class Meal:
    def __init__(self, meal_id, name, ingredients, instructions, servings):
        self.id = meal_id
        self.name = name
        self.ingredients = ingredients
        self.instructions = instructions
        self.servings = servings

    def add_ingredient(self, ingredient):
        self.ingredients.append(ingredient)
        
    