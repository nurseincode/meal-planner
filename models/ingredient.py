class Ingredient:
    def __init__(self, name, quantity, unit):
        self.name = name
        self.quantity = quantity
        self.unit = unit

chicken = Ingredient('chicken', 250, 'g')

print(chicken.name)
print(chicken.quantity)
print(chicken.unit)
