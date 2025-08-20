"""
Enclosure class for housing animals
"""

from animal import ICleanable
from exceptions import HabitatCapacityExceededError, IncompatibleSpeciesError
from typing import List, Optional
import random

class Enclosure(ICleanable):
    """Enclosure for housing animals"""
    
    # Species compatibility mapping
    HABITAT_COMPATIBILITY = {
        'Savanna': ['Lion', 'Zebra', 'Giraffe'],
        'Grassland': ['Elephant', 'Kangaroo'],
        'Forest': ['Monkey', 'Parrot', 'Bear', 'Panda', 'Tiger'],
        'Arctic': ['Penguin'],
        'Desert': ['Ostrich'],
        'Mountain': ['Eagle'],
        'Jungle': ['Monkey', 'Parrot', 'Tiger']
    }
    
    def __init__(self, name: str, capacity: int, enclosure_type: str):
        self._name = name
        self._capacity = capacity
        self._enclosure_type = enclosure_type
        self._animals = []
        self._cleanliness = 100  # 0-100, 100 = perfectly clean
        self._maintenance_cost = 10.0
    
    @property
    def name(self) -> str:
        return self._name
    
    @property
    def capacity(self) -> int:
        return self._capacity
    
    @property
    def enclosure_type(self) -> str:
        return self._enclosure_type
    
    @property
    def animals(self) -> List:
        return self._animals
    
    @property
    def cleanliness_level(self) -> int:
        return self._cleanliness
    
    @property
    def is_full(self) -> bool:
        return len(self._animals) >= self._capacity
    
    @property
    def animal_count(self) -> int:
        return len(self._animals)
    
    def add_animal(self, animal) -> str:
        """Add an animal to the enclosure"""
        if self.is_full:
            raise HabitatCapacityExceededError(self._capacity, len(self._animals))
        
        if animal.enclosure is not None:
            return f"{animal.name} is already in an enclosure"
        
        # Check habitat compatibility
        compatible_species = self.HABITAT_COMPATIBILITY.get(self._enclosure_type, [])
        if animal.species not in compatible_species:
            raise IncompatibleSpeciesError(animal.species, self._enclosure_type)
        
        self._animals.append(animal)
        animal.enclosure = self
        return f"{animal.name} added to {self._name}"
    
    def remove_animal(self, animal) -> str:
        """Remove an animal from the enclosure"""
        if animal in self._animals:
            self._animals.remove(animal)
            animal.enclosure = None
            return f"{animal.name} removed from {self._name}"
        return f"{animal.name} not found in {self._name}"
    
    def clean(self) -> str:
        """Clean the enclosure"""
        self._cleanliness = 100
        return f"{self._name} has been cleaned"
    
    def update_daily(self) -> dict:
        """Update enclosure status for a day"""
        self._cleanliness = max(0, self._cleanliness - 5)
        
        # Dirty enclosure affects animal happiness
        if self._cleanliness < 30:
            for animal in self._animals:
                animal._happiness = max(0, animal._happiness - 10)
        
        return {
            'name': self._name,
            'cleanliness': self._cleanliness,
            'animal_count': len(self._animals),
            'maintenance_cost': self._maintenance_cost
        }
    
    def get_info(self) -> dict:
        """Get enclosure information"""
        return {
            'name': self._name,
            'type': self._enclosure_type,
            'capacity': self._capacity,
            'current_animals': len(self._animals),
            'cleanliness': self._cleanliness,
            'animals': [str(animal) for animal in self._animals]
        }
    
    def __str__(self) -> str:
        return f"{self._name} ({self._enclosure_type}): {len(self._animals)}/{self._capacity} animals"
