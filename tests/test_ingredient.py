from models.ingredient import Ingredient

# Test creating an Ingredient object

chicken = Ingredient('Chicken', 250, 'g')

print(chicken.name)
print(chicken.quantity)
print(chicken.unit)
