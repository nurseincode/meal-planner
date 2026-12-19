class Ingredient:
    def __init__(self, name, quantity, unit):

        if not isinstance(name, str) or not name.strip():
            raise ValueError("Ingredient name must be a non-empty string.")

        if not isinstance(quantity, (int, float)) or isinstance(quantity, bool) or quantity <= 0:
            raise ValueError("Quantity must be a positive number.")

        if not isinstance(unit, str) or not unit.strip(): 
            raise ValueError("Unit must be a non-empty string.")

    
        self.name = name.strip()
        self.quantity = quantity
        self.unit = unit.strip()





