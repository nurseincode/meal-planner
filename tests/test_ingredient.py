from models.ingredient import Ingredient

# Test creating an Ingredient object

chicken = Ingredient('Chicken', 250, 'g')

print(chicken.name)
print(chicken.quantity)
print(chicken.unit)

# Test decimal quantity
olive_oil = Ingredient('Olive oil', 15.5, 'ml')

print(olive_oil.name)
print(olive_oil.quantity)
print(olive_oil.unit)

# Validation tests
#1. Test empty ingredient name
try:
    Ingredient(' ', 250, 'g')
except ValueError as error:
    print('\nName validation:', error)

#2. Test incorrect ingredient name data type
try:
    Ingredient(150, 150, 'g')
except ValueError as error:
    print('\nName data type validation:', error)

#3. Test incorrect ingredient unit data type
try:
    Ingredient('Chicken', 250, 123)
except ValueError as error:
    print('\nUnit validation:', error)

#4. Test incorrect ingredient quantity data type
try:
    Ingredient('Chicken', '250', 'g')
except ValueError as error:
    print('\nQuantity data type validation:', error)

#5. Test Boolean quantity
try:
    Ingredient('Chicken', True, 'g')
except ValueError as error:
    print('\nBoolean quantity validation:', error)

#6. Test zero quantity
try:
    Ingredient('Chicken', 0, 'g')
except ValueError as error:
    print('\nZero quantity validation:', error)

#7. Test negative quantity
try:
    Ingredient('Chicken', -250, 'g')
except ValueError as error:
    print('\nNegative quantity validation:', error)

#8. Test whitespace-only ingredient unit
try:
    Ingredient('Chicken', 250, ' ')
except ValueError as error:
    print('\nUnit validation:', error)

