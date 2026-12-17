
from models.ingredient import Ingredient
from models.meal import Meal

# 1. Create Ingredient objects
chicken = Ingredient('Chicken', 250, 'g')
rice = Ingredient('Rice', 200, 'g')
olive_oil = Ingredient('Olive oil', 15, 'ml')

# 2. Group ingredients
ingredients = [chicken, rice]

# 3. Create a Meal object
meal = Meal(
    1,
    'Chicken and rice',
    ingredients,
    'Cook the rice and chicken.',
    2
)

# 4. Test adding an ingredient
meal.add_ingredient(olive_oil)

print('\nAfter adding olive oil:')
for ingredient in meal.ingredients:
    print(ingredient.name, ingredient.quantity, ingredient.unit)

# 5. Test removing an ingredient
meal.remove_ingredient(olive_oil)

print('\nAfter removing olive oil:')
for ingredient in meal.ingredients:
    print(ingredient.name, ingredient.quantity, ingredient.unit)

# 6. Test updating the meal name
print('\nOriginal name:', meal.name)
meal.update_name('Garlic Chicken and Rice')
print('Updated name:', meal.name)

# 7. Test updating instructions
print('\nOriginal instructions:', meal.instructions)
meal.update_instructions('Season chicken and cook rice separately.')
print('Updated instructions:', meal.instructions)

# 8. Test updating servings
print('\nOriginal servings:', meal.servings)
meal.update_servings(1)
print('Updated servings:', meal.servings)

# Test ingredient validation
try:
    invalid_ingredient = [chicken, rice, 'checks']

    Meal(
        2,
        'Invalid meal',
        invalid_ingredient,
        'Test instructions.',
        2
    )

except ValueError as error:
    print('\nValidation caught the error:', error)


