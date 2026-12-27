"""
Test the Ingredient model.

Verify ingredient creation, attribute validation,
and successful and unsuccessful attribute updates.
"""
from models.ingredient import Ingredient



# 1. Test creating Ingredient objects


chicken = Ingredient('Chicken', 250, 'g')

print(chicken.name)
print(chicken.quantity)
print(chicken.unit)


# Test decimal quantity
olive_oil = Ingredient('Olive oil', 15.5, 'ml')

print(olive_oil.name)
print(olive_oil.quantity)
print(olive_oil.unit)



# 2. Constructor validation tests


# NAME VALIDATION

# 1. Test empty ingredient name
try:
    Ingredient(' ', 250, 'g')
except ValueError as error:
    print('\nName validation:', error)


# 2. Test incorrect ingredient name data type
try:
    Ingredient(150, 150, 'g')
except ValueError as error:
    print('\nName data type validation:', error)


# QUANTITY VALIDATION

# 3. Test incorrect ingredient quantity data type
try:
    Ingredient('Chicken', '250', 'g')
except ValueError as error:
    print('\nQuantity data type validation:', error)


# 4. Test Boolean quantity
try:
    Ingredient('Chicken', True, 'g')
except ValueError as error:
    print('\nBoolean quantity validation:', error)


# 5. Test zero quantity
try:
    Ingredient('Chicken', 0, 'g')
except ValueError as error:
    print('\nZero quantity validation:', error)


# 6. Test negative quantity
try:
    Ingredient('Chicken', -250, 'g')
except ValueError as error:
    print('\nNegative quantity validation:', error)


# UNIT VALIDATION

# 7. Test incorrect ingredient unit data type
try:
    Ingredient('Chicken', 250, 123)
except ValueError as error:
    print('\nUnit data type validation:', error)


# 8. Test whitespace-only ingredient unit
try:
    Ingredient('Chicken', 250, ' ')
except ValueError as error:
    print('\nUnit whitespace validation:', error)



# 3. Successful update method tests


# 1. Test update_name()
print('\nOriginal ingredient name:', chicken.name)
chicken.update_name('Free-range Chicken')
print('Updated ingredient name:', chicken.name)


# 2. Test update_quantity()
print('\nOriginal quantity:', chicken.quantity)
chicken.update_quantity(300)
print('Updated quantity:', chicken.quantity)


# 3. Test update_unit()
print('\nOriginal unit:', chicken.unit)
chicken.update_unit('grams')
print('Updated unit:', chicken.unit)

#4. Update method validation tests

# Name validation

#1. Test empty name update
try:
    chicken.update_name(' ')
except ValueError as error:
    print('\nUpdate name validation:', error)
#Verify original name remains unchanges after invalid update
    print('\nName after invalid update:', chicken.name)

#2. Test invalid quantity update
try:
    chicken.update_quantity('123')
except ValueError as error:
    print('\nUpdate quantity validation:', error)

#3. Test Boolean quantity validation
try:
    chicken.update_quantity(True)
except ValueError as error:
    print('\nUpdate Boolean quantity validation:', error)

#4. Test zero quantity
try:
    chicken.update_quantity(0)
except ValueError as error:
    print('\nUpdate zero quantity validation:', error)

#5. Test negative quantity
try:
    chicken.update_quantity(-1)
except ValueError as error:
    print('\nUpdate negative quantity validation:', error)
#Verify original quantity remains unchanges after invalid update
    print('\nQuantity after invalid quantity update:', chicken.quantity)

#6. Test update_unit()
try:
    chicken.update_unit(' ')
except ValueError as error:
    print('\nUpdate unit validation:', error)
#Verify original unit remains unchanges after invalid update
    print('\nUnit after invalid unit update:', chicken.unit)
