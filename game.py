"""
Game class for OzZoo - Main game logic controller
Implements Observer pattern for game state management
"""

from typing import List, Dict, Any, Optional
from animal import Animal
from mammals import Lion, Elephant, Monkey, Tiger, Giraffe, Bear, Zebra, Kangaroo, Panda
from birds import Eagle, Penguin, Parrot, Ostrich
from enclosure import Enclosure
from resource_manager import ResourceManager
from exceptions import InsufficientFundsError, HabitatCapacityExceededError, InsufficientFoodError, IncompatibleSpeciesError
import random
import pickle
import os

class GameObserver:
    """Observer interface for game state changes"""
    
    def update(self, event_type: str, data: Dict[str, Any]) -> None:
        """Update observer with game state change"""
        pass

class Game:
    """Main game controller using Observer pattern"""
    
    def __init__(self):
        self._observers: List[GameObserver] = []
        self._resource_manager = ResourceManager()
        self._animals: List[Animal] = []
        self._enclosures: List[Enclosure] = []
        self._day = 1
        self._game_over = False
        self._score = 0
        self._visitor_count = 0
        
        # Enhanced game over tracking
        self._poor_welfare_days = 0
        self._welfare_threshold = 30
        self._max_poor_welfare_days = 3
        
        # Initialize with some starting enclosures
        self._create_initial_enclosures()
    
    def add_observer(self, observer: GameObserver) -> None:
        """Add observer to game state changes"""
        self._observers.append(observer)
    
    def remove_observer(self, observer: GameObserver) -> None:
        """Remove observer from game state changes"""
        if observer in self._observers:
            self._observers.remove(observer)
    
    def _notify_observers(self, event_type: str, data: Dict[str, Any]) -> None:
        """Notify all observers of game state change"""
        for observer in self._observers:
            observer.update(event_type, data)
    
    def _create_initial_enclosures(self) -> None:
        """Create initial enclosures for the zoo"""
        enclosures = [
            Enclosure("Lion Den", 4, "Savanna"),
            Enclosure("Elephant House", 2, "Grassland"),
            Enclosure("Bird Aviary", 8, "Forest"),
            Enclosure("Monkey Island", 6, "Jungle"),
            Enclosure("Penguin Pool", 6, "Arctic")
        ]
        
        for enclosure in enclosures:
            self.add_enclosure(enclosure)
    
    def add_enclosure(self, enclosure: Enclosure) -> None:
        """Add new enclosure to the zoo"""
        self._enclosures.append(enclosure)
        self._notify_observers("enclosure_added", {"enclosure": enclosure})
    
    def buy_animal(self, animal_type: str, name: str, age: int) -> str:
        """Buy a new animal for the zoo"""
        animal_prices = {
            "lion": 5000.0,
            "elephant": 8000.0,
            "monkey": 1500.0,
            "tiger": 6000.0,
            "giraffe": 4000.0,
            "bear": 5500.0,
            "zebra": 3000.0,
            "kangaroo": 2800.0,
            "panda": 7000.0,
            "eagle": 3000.0,
            "penguin": 2500.0,
            "parrot": 1200.0,
            "ostrich": 3500.0
        }
        key = animal_type.strip().lower()
        if key not in animal_prices:
         return f"Invalid animal type: {animal_type}"

        price = animal_prices[key]
        try:
          self._resource_manager.spend_money(price, f"Purchased {name} the {animal_type}")
          animal = self._create_animal(animal_type, name, age)
          self._animals.append(animal)
          self._notify_observers("animal_purchased", {"animal": animal, "price": price})
          return f"Successfully purchased {name} the {animal_type} for ${price}"
        except InsufficientFundsError as e:
            return str(e)
    
    def _create_animal(self, animal_type: str, name: str, age: int) -> Animal:
        """Factory method to create animals"""
        animal_creators = {
            "lion": Lion,
            "elephant": Elephant,
            "monkey": Monkey,
            "tiger": Tiger,
            "giraffe": Giraffe,
            "bear": Bear,
            "zebra": Zebra,
            "kangaroo": Kangaroo,
            "panda": Panda,
            "eagle": Eagle,
            "penguin": Penguin,
            "parrot": Parrot,
            "ostrich": Ostrich
        }
        
        creator = animal_creators[animal_type.lower()]
        return creator(name, age)
    
    def place_animal_in_enclosure(self, animal: Animal, enclosure: Enclosure) -> str:
        """Place an animal in a specific enclosure"""
        try:
            message = enclosure.add_animal(animal)
            self._notify_observers("animal_placed", {"animal": animal, "enclosure": enclosure})
            return message
        except (HabitatCapacityExceededError, IncompatibleSpeciesError) as e:
            return str(e)
    
    def feed_animal(self, animal: Animal, food_type: str = None) -> str:
        """Feed a specific animal"""
        if food_type is None:
            food_type = animal.get_food_type()
        
        try:
            return animal.feed(food_type)
        except InsufficientFoodError as e:
            return str(e)
    
    def clean_enclosure(self, enclosure: Enclosure) -> str:
        """Clean a specific enclosure"""
        cost = 50.0  # Fixed cleaning cost
        try:
            self._resource_manager.spend_money(cost, f"Cleaned {enclosure.name}")
            return enclosure.clean()
        except InsufficientFundsError as e:
            return str(e)
    
    def next_day(self) -> Dict[str, Any]:
        """Advance game by one day"""
        self._day += 1
        
        # Calculate daily income from visitors
        self._calculate_visitor_income()
        
        # Update all animals
        for animal in self._animals:
            animal.update_daily()
        
        # Update all enclosures
        for enclosure in self._enclosures:
            enclosure.update_daily()
        
        # Calculate daily expenses
        daily_expenses = sum(animal.daily_maintenance_cost() for animal in self._animals)
        daily_expenses += sum(10.0 for _ in self._enclosures)  # Basic enclosure maintenance
        
        self._resource_manager.spend_money(daily_expenses, "Daily maintenance costs")
        
        # Update score based on animal welfare
        self._update_score()
        
        # Check game over conditions
        self._check_game_over()
        
        report = {
            'day': self._day,
            'balance': self._resource_manager.balance,
            'animals': len(self._animals),
            'enclosures': len(self._enclosures),
            'score': self._score,
            'visitor_count': self._visitor_count
        }
        
        self._notify_observers("day_advanced", report)
        return report
    
    def _calculate_visitor_income(self) -> None:
        """Calculate income from visitors based on zoo quality"""
        base_income = 100.0
        
        # Bonus for each animal
        animal_bonus = len(self._animals) * 50.0
        
        # Bonus for animal welfare
        welfare_bonus = 0
        for animal in self._animals:
            welfare_score = animal.get_welfare_score()
            welfare_bonus += welfare_score * 2.0
        
        # Bonus for clean enclosures
        cleanliness_bonus = 0
        for enclosure in self._enclosures:
            cleanliness_bonus += enclosure.cleanliness_level * 0.5
        
        total_income = base_income + animal_bonus + welfare_bonus + cleanliness_bonus
        self._visitor_count = int(total_income / 10)  # 1 visitor per $10 income
        
        self._resource_manager.add_income(total_income, f"Visitor income day {self._day}")
    
    def _update_score(self) -> None:
        """Update game score based on zoo performance"""
        score = 0
        
        # Points for animals
        score += len(self._animals) * 100
        
        # Points for animal welfare
        for animal in self._animals:
            score += animal.get_welfare_score()
        
        # Points for variety
        species = set(animal.species for animal in self._animals)
        score += len(species) * 200
        
        # Points for money
        score += int(self._resource_manager.balance / 100)
        
        self._score = score
    
    def _check_game_over(self) -> None:
        """Check if game should end"""
        if self._resource_manager.balance < 0:
            self._game_over = True
            self._notify_observers("game_over", {"reason": "bankruptcy"})
        elif len(self._animals) == 0 and self._resource_manager.balance < 1000:
            self._game_over = True
            self._notify_observers("game_over", {"reason": "no_animals"})
        else:
            # Check average animal welfare
            if self._animals:
                total_welfare = sum(animal.get_welfare_score() for animal in self._animals)
                average_welfare = total_welfare / len(self._animals)
                
                if average_welfare < self._welfare_threshold:
                    self._poor_welfare_days += 1
                    if self._poor_welfare_days >= self._max_poor_welfare_days:
                        self._game_over = True
                        self._notify_observers("game_over", {"reason": "poor_animal_welfare"})
                else:
                    self._poor_welfare_days = 0  # Reset counter if welfare improves
    
    def get_animals(self) -> List[Animal]:
        """Get all animals in the zoo"""
        return self._animals
    
    def get_enclosures(self) -> List[Enclosure]:
        """Get all enclosures in the zoo"""
        return self._enclosures
    
    def get_available_enclosures(self) -> List[Enclosure]:
        """Get enclosures with available space"""
        return [e for e in self._enclosures if not e.is_full]
    
    def get_animal_by_name(self, name: str) -> Optional[Animal]:
        """Find animal by name"""
        for animal in self._animals:
            if animal.name == name:
                return animal
        return None
    
    def get_enclosure_by_name(self, name: str) -> Optional[Enclosure]:
        """Find enclosure by name"""
        for enclosure in self._enclosures:
            if enclosure.name == name:
                return enclosure
        return None
    
    def breed_animals(self, animal1: Animal, animal2: Animal) -> str:
        """Breed two animals if conditions are met"""
        # Check if same species
        if animal1.species != animal2.species:
            return f"Cannot breed {animal1.species} with {animal2.species} - different species"
        
        # Check if both can breed
        if not animal1.can_breed():
            return f"{animal1.name} is not ready to breed (health: {animal1.health}, happiness: {animal1.happiness}, hunger: {animal1.hunger})"
        
        if not animal2.can_breed():
            return f"{animal2.name} is not ready to breed (health: {animal2.health}, happiness: {animal2.happiness}, hunger: {animal2.hunger})"
        
        # Check if in same enclosure
        if animal1.enclosure != animal2.enclosure or animal1.enclosure is None:
            return f"{animal1.name} and {animal2.name} must be in the same enclosure to breed"
        
        # Breeding cost
        breeding_cost = 200.0
        try:
            self._resource_manager.spend_money(breeding_cost, f"Breeding {animal1.name} and {animal2.name}")
        except InsufficientFundsError as e:
            return str(e)
        
        # Simulate breeding success (60% chance)
        if random.random() < 0.6:
            # Create new baby animal
            baby_name = f"Baby {animal1.species}"
            baby = self._create_animal(animal1.species.lower(), baby_name, 0)
            self._animals.append(baby)
            
            # Try to place in same enclosure
            try:
                animal1.enclosure.add_animal(baby)
                self._notify_observers("animal_bred", {"parents": [animal1, animal2], "baby": baby})
                return f"Success! {animal1.name} and {animal2.name} had a baby: {baby_name}"
            except HabitatCapacityExceededError:
                return f"Success! {animal1.name} and {animal2.name} had a baby: {baby_name}, but enclosure is full. Baby needs to be placed manually."
        else:
            return f"Breeding attempt between {animal1.name} and {animal2.name} was unsuccessful"
    
    def save_game(self, filename: str) -> str:
        """Save the current game state to a file"""
        try:
            # Prepare game state for saving
            game_state = {
                'day': self._day,
                'score': self._score,
                'game_over': self._game_over,
                'visitor_count': self._visitor_count,
                'poor_welfare_days': self._poor_welfare_days,
                'animals': [],
                'enclosures': [],
                'animal_enclosure_mapping': {}
            }
            
            # Save animals
            for i, animal in enumerate(self._animals):
                animal_data = {
                    'index': i,
                    'name': animal.name,
                    'age': animal.age,
                    'species': animal.species,
                    'price': animal.price,
                    'hunger': animal._hunger,
                    'health': animal._health,
                    'happiness': animal._happiness,
                    'is_sick': animal._is_sick,
                    'days_since_fed': animal._days_since_fed
                }
                game_state['animals'].append(animal_data)
                
                # Map animal to enclosure
                if animal.enclosure:
                    enclosure_index = self._enclosures.index(animal.enclosure)
                    game_state['animal_enclosure_mapping'][i] = enclosure_index
            
            # Save enclosures
            for enclosure in self._enclosures:
                enclosure_data = {
                    'name': enclosure.name,
                    'capacity': enclosure.capacity,
                    'enclosure_type': enclosure.enclosure_type,
                    'cleanliness': enclosure._cleanliness,
                    'maintenance_cost': enclosure._maintenance_cost
                }
                game_state['enclosures'].append(enclosure_data)
            
            # Save to file
            with open(filename, 'wb') as f:
                pickle.dump(game_state, f)
            
            # Save resource manager state
            resource_filename = filename.replace('.pkl', '_resources.json')
            self._resource_manager.save_state(resource_filename)
            
            return f"Game saved successfully to {filename}"
            
        except Exception as e:
            return f"Error saving game: {str(e)}"
    
    def load_game(self, filename: str) -> str:
        """Load game state from a file"""
        try:
            if not os.path.exists(filename):
                return f"Save file {filename} not found"
            
            # Load game state
            with open(filename, 'rb') as f:
                game_state = pickle.load(f)
            
            # Clear current state
            self._animals.clear()
            self._enclosures.clear()
            
            # Restore basic game state
            self._day = game_state['day']
            self._score = game_state['score']
            self._game_over = game_state['game_over']
            self._visitor_count = game_state['visitor_count']
            self._poor_welfare_days = game_state.get('poor_welfare_days', 0)
            
            # Restore enclosures
            for enclosure_data in game_state['enclosures']:
                enclosure = Enclosure(
                    enclosure_data['name'],
                    enclosure_data['capacity'],
                    enclosure_data['enclosure_type']
                )
                enclosure._cleanliness = enclosure_data['cleanliness']
                enclosure._maintenance_cost = enclosure_data['maintenance_cost']
                self._enclosures.append(enclosure)
            
            # Restore animals
            for animal_data in game_state['animals']:
                animal = self._create_animal(
                    animal_data['species'].lower(),
                    animal_data['name'],
                    animal_data['age']
                )
                # Restore animal state
                animal._hunger = animal_data['hunger']
                animal._health = animal_data['health']
                animal._happiness = animal_data['happiness']
                animal._is_sick = animal_data['is_sick']
                animal._days_since_fed = animal_data['days_since_fed']
                self._animals.append(animal)
            
            # Restore animal-enclosure relationships
            for animal_index, enclosure_index in game_state['animal_enclosure_mapping'].items():
                animal = self._animals[int(animal_index)]
                enclosure = self._enclosures[enclosure_index]
                enclosure._animals.append(animal)
                animal._enclosure = enclosure
            
            # Load resource manager state
            resource_filename = filename.replace('.pkl', '_resources.json')
            self._resource_manager.load_state(resource_filename)
            
            self._notify_observers("game_loaded", {"filename": filename})
            return f"Game loaded successfully from {filename}"
            
        except Exception as e:
            return f"Error loading game: {str(e)}"
    
    def get_game_state(self) -> Dict[str, Any]:
        """Get complete game state"""
        return {
            'day': self._day,
            'balance': self._resource_manager.balance,
            'score': self._score,
            'animals': len(self._animals),
            'enclosures': len(self._enclosures),
            'game_over': self._game_over,
            'visitor_count': self._visitor_count,
            'poor_welfare_days': self._poor_welfare_days
        }
