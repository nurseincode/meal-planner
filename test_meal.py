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

print("\nAfter adding olive_oil")

for ingredient in meal.ingredients:
    print(ingredient.name)


meal.remove_ingredient(olive_oil)

print("\nAfter removing olive_oil")


for ingredient in meal.ingredients:
    print(ingredient.name)


print("\nOriginal meal name:", meal.name)

meal.update_name("Garlic Chicken and Rice")

print("Updated meal name:", meal.name)

print("\nOriginal instructions:", meal.instructions)

meal.update_instructions(
    "Season the chicken, fry until golden,"
    "cook the rice separately and serve together"
)

print("Updated instructions:", meal.instructions)

print("Original servings:", meal.servings)
meal.update_servings(1)
print("Updated servings:", meal.servings)


