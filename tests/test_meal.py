"""
Test the Meal model.

Verify meal creation, ingredient management,
attribute updates and input validation.
"""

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

# Successful behaviour tests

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

# Validation tests

# 9. Test meal constructor validation
try:
    invalid_ingredients = [chicken, rice, 'checks']

    Meal(
        2,
        'Invalid meal',
        invalid_ingredients,
        'Test instructions.',
        2
    )

except ValueError as error:
    print('\nMeal ingredient validation:', error)


#10. Test add_ingredient validation
try:
    meal.add_ingredient('checks')
except ValueError as error:
    print('\nAdd ingredient validation:', error)


#11. Test remove_ingredient - wrong data type
try:
    meal.remove_ingredient('checks')
except ValueError as error:
    print('\nRemove ingredient type validation:', error)

#12. Test remove_ingredient - ingredient not found
try:
    beef = Ingredient('Beef', 200, 'g')
    meal.remove_ingredient(beef)
except ValueError as error:
    print('\nRemove ingredient membership validation:', error)

#13. Test preventing removal of the final ingredient
try:
    meal.remove_ingredient(chicken)
    meal.remove_ingredient(rice)
except ValueError as error:
    print('\nFinal ingredient validation:', error)

#14. Test update_name validation
try:
    meal.update_name(' ')
except ValueError as error:
    print('\nName validation:', error)

#15. Test update_instructions validation
try:
    meal.update_instructions(' ')
except ValueError as error:
    print('\nInstructions validation:', error)

#16. Test update_servings validation - zero 
try:
    meal.update_servings(0)
except ValueError as error:
    print('\nServings validation:', error)

#17. Test update_unit validation - wrong data type
try:
    meal.update_servings(2.5)
except ValueError as error:
    print('\nServings type validation:', error)

