"""
Custom exceptions for OzZoo game
"""

class OzZooException(Exception):
    """Base exception for OzZoo game"""
    pass

class InsufficientFundsError(OzZooException):
    """Raised when trying to spend more money than available"""
    def __init__(self, amount_needed, amount_available):
        self.amount_needed = amount_needed
        self.amount_available = amount_available
        super().__init__(f"Insufficient funds: ${amount_needed} needed, ${amount_available} available")

class HabitatCapacityExceededError(OzZooException):
    """Raised when trying to add animals beyond enclosure capacity"""
    def __init__(self, capacity, current_count):
        self.capacity = capacity
        self.current_count = current_count
        super().__init__(f"Enclosure capacity exceeded: {current_count}/{capacity} animals")

class InvalidAnimalTypeError(OzZooException):
    """Raised when trying to create an invalid animal type"""
    pass

class AnimalNotFoundError(OzZooException):
    """Raised when trying to access a non-existent animal"""
    pass

class InsufficientFoodError(OzZooException):
    """Raised when trying to feed animals without enough food in inventory"""
    def __init__(self, food_type, amount_needed, amount_available):
        self.food_type = food_type
        self.amount_needed = amount_needed
        self.amount_available = amount_available
        super().__init__(f"Insufficient {food_type}: {amount_needed} needed, {amount_available} available")

class IncompatibleSpeciesError(OzZooException):
    """Raised when trying to place an animal in an incompatible enclosure"""
    def __init__(self, species, enclosure_type):
        self.species = species
        self.enclosure_type = enclosure_type
        super().__init__(f"{species} is not compatible with {enclosure_type} enclosure")
