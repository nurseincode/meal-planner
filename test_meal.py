from models.ingredient import Ingredient
from models.meal import Meal

chicken = Ingredient('Chicken', 250, 'g')
rice = Ingredient('Rice', 200, 'g')
olive_oil = Ingredient('Olive oil', 15, 'ml')


ingredients = [chicken, rice]


meal = Meal(
    1,
    'Chicken and rice',
    ingredients,
    'Cook the rice and chicken.',
    2
)

meal.add_ingredient(olive_oil)

print(meal.name)
print(meal.servings)




for ingredient in meal.ingredients:
    print(ingredient.name, ingredient.quantity, ingredient.unit)