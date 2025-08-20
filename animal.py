"""
Abstract base classes and interfaces for animal hierarchy
"""

from abc import ABC, abstractmethod
from typing import Dict, Any
import random

class ICleanable(ABC):
    """Interface for cleanable objects"""
    
    @abstractmethod
    def clean(self) -> str:
        """Clean the object and return status message"""
        pass
    
    @property
    @abstractmethod
    def cleanliness_level(self) -> int:
        """Return cleanliness level (0-100)"""
        pass

class Animal(ICleanable, ABC):
    """Abstract base class for all animals"""
    
    def __init__(self, name: str, age: int, species: str, price: float):
        self._name = name
        self._age = age
        self._species = species
        self._price = price
        self._hunger = 50  # 0-100, 100 = starving
        self._health = 100  # 0-100, 100 = perfect health
        self._happiness = 50  # 0-100, 100 = very happy
        self._is_sick = False
        self._days_since_fed = 0
        self._enclosure = None
        
    # Properties for encapsulation
    @property
    def name(self) -> str:
        return self._name
    
    @property
    def age(self) -> int:
        return self._age
    
    @property
    def species(self) -> str:
        return self._species
    
    @property
    def price(self) -> float:
        return self._price
    
    @property
    def hunger(self) -> int:
        return self._hunger
    
    @property
    def health(self) -> int:
        return self._health
    
    @property
    def happiness(self) -> int:
        return self._happiness
    
    @property
    def is_sick(self) -> bool:
        return self._is_sick
    
    @property
    def enclosure(self):
        return self._enclosure
    
    @enclosure.setter
    def enclosure(self, value):
        self._enclosure = value
    
    @abstractmethod
    def make_sound(self) -> str:
        """Return the sound this animal makes"""
        pass
    
    @abstractmethod
    def get_food_type(self) -> str:
        """Return the type of food this animal eats"""
        pass
    
    @abstractmethod
    def daily_maintenance_cost(self) -> float:
        """Return daily maintenance cost for this animal"""
        pass
    
    def feed(self, food_type: str, food_quality: int = 100) -> str:
        """Feed the animal and return status message"""
        # Import here to avoid circular imports
        from resource_manager import ResourceManager
        
        resource_manager = ResourceManager()
        
        # Check if we have the right food type for this animal
        required_food = self.get_food_type()
        if food_type != required_food:
            return f"{self._name} cannot eat {food_type}. Needs {required_food}."
        
        # Use food from inventory (this will raise InsufficientFoodError if not enough)
        resource_manager.use_food(food_type, 1)
        
        # Feed the animal using helper methods
        self._delta_hunger(-food_quality)
        self._days_since_fed = 0
        self._delta_happiness(10)
        return f"{self._name} has been fed {food_type}. Hunger reduced to {self._hunger}"
    
    def medicate(self) -> str:
        """Give medicine to the animal"""
        if self._is_sick:
            self._delta_health(30)
            self._is_sick = False
            return f"{self._name} has been medicated and is no longer sick"
        else:
            return f"{self._name} doesn't need medication"
    
    def update_daily(self) -> Dict[str, Any]:
        """Update animal stats for a day"""
        self._days_since_fed += 1
        self._delta_hunger(5)
        
        if self._hunger > 80:
            self._delta_health(-10)
            self._delta_happiness(-15)
        elif self._hunger > 60:
            self._delta_health(-5)
            self._delta_happiness(-10)
        
        if self._health < 30:
            self._is_sick = True
            
        if self._happiness < 20:
            self._delta_health(-5)
        
        # Random events
        if random.random() < 0.05:  # 5% chance of random mood change
            self._delta_happiness(random.randint(-20, 20))
        
        return {
            'name': self._name,
            'hunger': self._hunger,
            'health': self._health,
            'happiness': self._happiness,
            'is_sick': self._is_sick
        }
    
    def play(self) -> str:
        """Play with the animal to increase happiness"""
        self._delta_happiness(15)
        self._delta_hunger(5)  # Playing makes them slightly hungrier
        return f"Played with {self._name}. Happiness increased to {self._happiness}"
    
    def groom(self) -> str:
        """Groom the animal to increase happiness and health"""
        self._delta_happiness(10)
        self._delta_health(5)
        return f"Groomed {self._name}. Happiness and health improved"
    
    def get_summary(self) -> Dict[str, Any]:
        """Get comprehensive summary of animal's status"""
        return {
            'name': self._name,
            'species': self._species,
            'age': self._age,
            'health': self._health,
            'hunger': self._hunger,
            'happiness': self._happiness,
            'is_sick': self._is_sick,
            'welfare_score': self.get_welfare_score(),
            'can_breed': self.can_breed(),
            'price': self._price
        }
    
    def can_breed(self) -> bool:
        """Check if animal can breed"""
        return (self._age >= 2 and 
                self._health >= 70 and 
                self._happiness >= 60 and 
                self._hunger <= 40)
    
    def _delta_hunger(self, amount: int) -> None:
        """Adjust hunger level by given amount, clamping to [0, 100].
        
        Args:
            amount: The amount to adjust hunger by (positive increases hunger)
        """
        self._hunger = max(0, min(100, self._hunger + amount))

    def _delta_health(self, amount: int) -> None:
        """Adjust health level by given amount, clamping to [0, 100].
        
        Args:
            amount: The amount to adjust health by (positive increases health)
        """
        self._health = max(0, min(100, self._health + amount))

    def _delta_happiness(self, amount: int) -> None:
        """Adjust happiness level by given amount, clamping to [0, 100].
        
        Args:
            amount: The amount to adjust happiness by (positive increases happiness)
        """
        self._happiness = max(0, min(100, self._happiness + amount))

    def get_welfare_score(self) -> int:
        """Calculate overall welfare score"""
        return (self._health + (100 - self._hunger) + self._happiness) // 3

    def __str__(self) -> str:
        return f"{self._name} ({self._species}) - Health: {self._health}, Hunger: {self._hunger}, Happiness: {self._happiness}"
