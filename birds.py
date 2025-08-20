"""
Bird classes inheriting from Animal
"""

from animal import Animal
import random

class Bird(Animal):
    """Base class for birds"""
    
    def __init__(self, name: str, age: int, species: str, price: float):
        super().__init__(name, age, species, price)
        self._wing_span = 0.0
        self._can_fly = True
    
    def get_food_type(self) -> str:
        return "seeds and insects"
    
    def daily_maintenance_cost(self) -> float:
        return 8.0
    
    def make_sound(self) -> str:
        return "chirp"
    
    def needs_cleaning(self) -> bool:
        return random.random() < 0.3
    
    def clean(self) -> str:
        return f"Cleaned {self._name}'s bird perch and surrounding area"

class Eagle(Bird):
    """Eagle class - bird of prey"""
    
    def __init__(self, name: str, age: int):
        super().__init__(name, age, "Eagle", 3000.0)
        self._wing_span = 2.0
        self._can_fly = True
    
    def make_sound(self) -> str:
        return "SCREECH!"
    
    def get_food_type(self) -> str:
        return "meat and fish"
    
    def daily_maintenance_cost(self) -> float:
        return 25.0
    
    def special_behavior(self) -> str:
        return f"{self._name} is soaring high above the enclosure"

class Penguin(Bird):
    """Penguin class - flightless bird"""
    
    def __init__(self, name: str, age: int):
        super().__init__(name, age, "Penguin", 2500.0)
        self._wing_span = 0.3
        self._can_fly = False
    
    def make_sound(self) -> str:
        return "HONK!"
    
    def get_food_type(self) -> str:
        return "fish and krill"
    
    def daily_maintenance_cost(self) -> float:
        return 20.0
    
    def special_behavior(self) -> str:
        return f"{self._name} is sliding on its belly across the ice"

class Parrot(Bird):
    """Parrot class - colorful talking bird"""
    
    def __init__(self, name: str, age: int):
        super().__init__(name, age, "Parrot", 1200.0)
        self._wing_span = 0.5
        self._can_fly = True
        self._vocabulary = ["Hello", "Pretty bird", "OzZoo is great!"]
    
    def make_sound(self) -> str:
        return f"SQUAWK! {random.choice(self._vocabulary)}"
    
    def get_food_type(self) -> str:
        return "fruits and seeds"
    
    def daily_maintenance_cost(self) -> float:
        return 12.0
    
    def special_behavior(self) -> str:
        return f"{self._name} is mimicking visitor voices"

class Ostrich(Bird):
    """Ostrich class - largest flightless bird"""
    
    def __init__(self, name: str, age: int):
        super().__init__(name, age, "Ostrich", 3500.0)
        self._wing_span = 2.0
        self._can_fly = False
    
    def make_sound(self) -> str:
        return "BOOM!"
    
    def get_food_type(self) -> str:
        return "plants and seeds"
    
    def daily_maintenance_cost(self) -> float:
        return 30.0
    
    def special_behavior(self) -> str:
        return f"{self._name} is running at high speed"
