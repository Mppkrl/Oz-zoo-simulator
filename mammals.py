"""
Mammal classes inheriting from Animal
Demonstrates inheritance, polymorphism, and encapsulation
"""

from animal import Animal
import random

class Mammal(Animal):
    """Base class for mammals - demonstrates inheritance"""
    
    def __init__(self, name: str, age: int, species: str, price: float):
        super().__init__(name, age, species, price)
        self._fur_color = "brown"
        self._gestation_period = 0
    
    def make_sound(self) -> str:
        """Polymorphism - overridden in subclasses"""
        return "generic mammal sound"
    
    def get_food_type(self) -> str:
        """Encapsulation - protected method"""
        return "plants and meat"
    
    def daily_maintenance_cost(self) -> float:
        return 15.0
    
    def _calculate_breeding_success(self) -> float:
        """Protected method - encapsulation"""
        return 0.7 if self._health > 80 else 0.3

class Lion(Mammal):
    """Lion class - apex predator"""
    
    def __init__(self, name: str, age: int):
        super().__init__(name, age, "Lion", 5000.0)
        self._fur_color = "golden"
        self._gestation_period = 110
    
    def make_sound(self) -> str:
        """Polymorphism - specific lion sound"""
        return "ROAR!"
    
    def get_food_type(self) -> str:
        return "meat"
    
    def daily_maintenance_cost(self) -> float:
        return 50.0
    
    def hunt_behavior(self) -> str:
        """Lion-specific behavior"""
        return f"{self._name} is stalking prey with the pride"

    def clean(self) -> str:
        """Clean the lion's savanna habitat"""
        return f"{self._name}'s savanna habitat has been cleaned and refreshed"

    @property
    def cleanliness_level(self) -> int:
        """Return cleanliness level (0-100)"""
        return random.randint(70, 95)

class Elephant(Mammal):
    """Elephant class - largest land mammal"""
    
    def __init__(self, name: str, age: int):
        super().__init__(name, age, "Elephant", 8000.0)
        self._fur_color = "gray"
        self._gestation_period = 660
    
    def make_sound(self) -> str:
        return "TRUMPET!"
    
    def get_food_type(self) -> str:
        return "vegetation and fruits"
    
    def daily_maintenance_cost(self) -> float:
        return 100.0
    
    def use_trunk(self) -> str:
        """Elephant-specific behavior"""
        return f"{self._name} is using its trunk to spray water"

    def clean(self) -> str:
        """Clean the elephant's habitat"""
        return f"{self._name}'s elephant habitat has been cleaned and watered"

    @property
    def cleanliness_level(self) -> int:
        """Return cleanliness level (0-100)"""
        return random.randint(80, 95)

class Monkey(Mammal):
    """Monkey class - intelligent primate"""
    
    def __init__(self, name: str, age: int):
        super().__init__(name, age, "Monkey", 1500.0)
        self._fur_color = "brown"
        self._gestation_period = 165
    
    def make_sound(self) -> str:
        return "OOH OOH AAH AAH!"
    
    def get_food_type(self) -> str:
        return "fruits and insects"
    
    def daily_maintenance_cost(self) -> float:
        return 25.0
    
    def swing_behavior(self) -> str:
        """Monkey-specific behavior"""
        return f"{self._name} is swinging from branch to branch"

    def clean(self) -> str:
        """Clean the monkey's jungle habitat"""
        return f"{self._name}'s jungle habitat has been cleaned and enriched"

    @property
    def cleanliness_level(self) -> int:
        """Return cleanliness level (0-100)"""
        return random.randint(75, 95)

class Tiger(Mammal):
    """Tiger class - solitary predator"""
    
    def __init__(self, name: str, age: int):
        super().__init__(name, age, "Tiger", 6000.0)
        self._fur_color = "orange with black stripes"
        self._gestation_period = 103
    
    def make_sound(self) -> str:
        return "GROWL!"
    
    def get_food_type(self) -> str:
        return "meat"
    
    def daily_maintenance_cost(self) -> float:
        return 60.0
    
    def stalk_behavior(self) -> str:
        """Tiger-specific behavior"""
        return f"{self._name} is silently stalking through tall grass"

    def clean(self) -> str:
        """Clean the tiger's forest habitat"""
        return f"{self._name}'s forest habitat has been cleaned and refreshed"

    @property
    def cleanliness_level(self) -> int:
        """Return cleanliness level (0-100)"""
        return random.randint(80, 98)

class Giraffe(Mammal):
    """Giraffe class - tallest mammal"""
    
    def __init__(self, name: str, age: int):
        super().__init__(name, age, "Giraffe", 4000.0)
        self._fur_color = "tan with brown spots"
        self._gestation_period = 457
    
    def make_sound(self) -> str:
        return "HUMPH!"
    
    def get_food_type(self) -> str:
        return "leaves from tall trees"
    
    def daily_maintenance_cost(self) -> float:
        return 45.0
    
    def reach_high_branches(self) -> str:
        """Giraffe-specific behavior"""
        return f"{self._name} is reaching leaves from the tallest trees"

    def clean(self) -> str:
        """Clean the giraffe's savanna habitat"""
        return f"{self._name}'s savanna habitat has been cleaned and tall trees maintained"

    @property
    def cleanliness_level(self) -> int:
        """Return cleanliness level (0-100)"""
        return random.randint(75, 90)

class Bear(Mammal):
    """Bear class - omnivorous mammal"""
    
    def __init__(self, name: str, age: int):
        super().__init__(name, age, "Bear", 5500.0)
        self._fur_color = "brown"
        self._gestation_period = 220
    
    def make_sound(self) -> str:
        return "GRRR!"
    
    def get_food_type(self) -> str:
        return "fish and berries"
    
    def daily_maintenance_cost(self) -> float:
        return 55.0
    
    def fish_behavior(self) -> str:
        """Bear-specific behavior"""
        return f"{self._name} is catching fish from the stream"

    def clean(self) -> str:
        """Clean the bear's enclosure"""
        return f"{self._name}'s enclosure has been cleaned"

    @property
    def cleanliness_level(self) -> int:
        """Return cleanliness level (0-100)"""
        return 85

class Zebra(Mammal):
    """Zebra class - striped herbivore"""
    
    def __init__(self, name: str, age: int):
        super().__init__(name, age, "Zebra", 3000.0)
        self._fur_color = "black and white stripes"
        self._gestation_period = 365
    
    def make_sound(self) -> str:
        return "NEIGH!"
    
    def get_food_type(self) -> str:
        return "grass and plants"
    
    def daily_maintenance_cost(self) -> float:
        return 35.0
    
    def herd_behavior(self) -> str:
        """Zebra-specific behavior"""
        return f"{self._name} is running with the herd"

    def clean(self) -> str:
        """Clean the zebra's enclosure"""
        return f"{self._name}'s enclosure has been cleaned"

    @property
    def cleanliness_level(self) -> int:
        """Return cleanliness level (0-100)"""
        return 90

class Kangaroo(Mammal):
    """Kangaroo class - marsupial from Australia"""
    
    def __init__(self, name: str, age: int):
        super().__init__(name, age, "Kangaroo", 2800.0)
        self._fur_color = "gray"
        self._gestation_period = 33
    
    def make_sound(self) -> str:
        return "CHUFF!"
    
    def get_food_type(self) -> str:
        return "grass and leaves"
    
    def daily_maintenance_cost(self) -> float:
        return 30.0
    
    def hop_behavior(self) -> str:
        """Kangaroo-specific behavior"""
        return f"{self._name} is hopping across the enclosure"

    def clean(self) -> str:
        """Clean the kangaroo's outback habitat"""
        return f"{self._name}'s outback habitat has been cleaned and grass refreshed"

    @property
    def cleanliness_level(self) -> int:
        """Return cleanliness level (0-100)"""
        return random.randint(70, 85)

class Panda(Mammal):
    """Panda class - bamboo specialist"""
    
    def __init__(self, name: str, age: int):
        super().__init__(name, age, "Panda", 7000.0)
        self._fur_color = "black and white"
        self._gestation_period = 135
    
    def make_sound(self) -> str:
        return "BLEAT!"
    
    def get_food_type(self) -> str:
        return "bamboo"
    
    def daily_maintenance_cost(self) -> float:
        return 80.0
    
    def eat_bamboo_behavior(self) -> str:
        """Panda-specific behavior"""
        return f"{self._name} is peacefully eating bamboo shoots"
