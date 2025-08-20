"""
Resource Manager for OzZoo game
Implements financial management and resource allocation using Singleton pattern
"""

from exceptions import InsufficientFundsError, InsufficientFoodError
from typing import Dict, Any
import json

class ResourceManager:
    """Singleton class for managing zoo finances and resources"""
    
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(ResourceManager, cls).__new__(cls)
            cls._instance._initialized = False
        return cls._instance
    
    def __init__(self):
        if self._initialized:
            return
        self._initialized = True
        self._balance = 10000.0  # Starting balance
        self._daily_income = 0.0
        self._daily_expenses = 0.0
        self._transaction_history = []
        # Food inventory system
        self._food_inventory = {
            'meat': 100,
            'seeds': 100,
            'fish': 100,
            'fruits': 100,
            'vegetation': 100,
            'bamboo': 100,
            'grass': 100,
            'berries': 100,
            'leaves from tall trees': 100,
            'plants and seeds': 100,
            'fish and krill': 100,
            'fruits and seeds': 100,
            'plants and meat': 100,
            'vegetation and fruits': 100,
            'fruits and insects': 100,
            'fish and berries': 100,
            'grass and plants': 100,
            'grass and leaves': 100,
            'meat and fish': 100
        }
    
    @property
    def balance(self) -> float:
        """Get current balance (encapsulation)"""
        return self._balance
    
    @property
    def daily_income(self) -> float:
        """Get daily income"""
        return self._daily_income
    
    @property
    def daily_expenses(self) -> float:
        """Get daily expenses"""
        return self._daily_expenses
    
    def add_income(self, amount: float, description: str) -> None:
        """Add income to the zoo"""
        self._balance += amount
        self._daily_income += amount
        self._transaction_history.append({
            'type': 'income',
            'amount': amount,
            'description': description,
            'balance': self._balance
        })
    
    def spend_money(self, amount: float, description: str) -> None:
        """Spend money from the zoo budget"""
        if amount > self._balance:
            raise InsufficientFundsError(amount, self._balance)
        
        self._balance -= amount
        self._daily_expenses += amount
        self._transaction_history.append({
            'type': 'expense',
            'amount': amount,
            'description': description,
            'balance': self._balance
        })
    
    def get_financial_report(self) -> Dict[str, Any]:
        """Get comprehensive financial report"""
        return {
            'balance': self._balance,
            'daily_income': self._daily_income,
            'daily_expenses': self._daily_expenses,
            'net_daily_change': self._daily_income - self._daily_expenses,
            'transaction_count': len(self._transaction_history)
        }
    
    def reset_daily_totals(self) -> None:
        """Reset daily income and expense counters"""
        self._daily_income = 0.0
        self._daily_expenses = 0.0
    
    def buy_food(self, food_type: str, quantity: int) -> None:
        """Buy food for the zoo inventory"""
        cost = quantity * 5.0  # $5 per unit of food
        
        if cost > self._balance:
            raise InsufficientFundsError(cost, self._balance)
        
        # Spend the money
        self.spend_money(cost, f"Purchased {quantity} units of {food_type}")
        
        # Add to inventory
        if food_type in self._food_inventory:
            self._food_inventory[food_type] += quantity
        else:
            self._food_inventory[food_type] = quantity
    
    def use_food(self, food_type: str, quantity: int = 1) -> None:
        """Use food from inventory (for feeding animals)"""
        if food_type not in self._food_inventory:
            raise InsufficientFoodError(food_type, quantity, 0)
        
        available = self._food_inventory[food_type]
        if available < quantity:
            raise InsufficientFoodError(food_type, quantity, available)
        
        self._food_inventory[food_type] -= quantity
    
    def get_food_inventory(self) -> Dict[str, int]:
        """Get current food inventory"""
        return self._food_inventory.copy()
    
    def get_food_quantity(self, food_type: str) -> int:
        """Get quantity of specific food type"""
        return self._food_inventory.get(food_type, 0)
    
    def save_state(self, filename: str) -> None:
        """Save resource manager state to file"""
        state = {
            'balance': self._balance,
            'transaction_history': self._transaction_history[-50:],  # Last 50 transactions
            'food_inventory': self._food_inventory
        }
        with open(filename, 'w') as f:
            json.dump(state, f, indent=2)
    
    def load_state(self, filename: str) -> None:
        """Load resource manager state from file"""
        try:
            with open(filename, 'r') as f:
                state = json.load(f)
                self._balance = state['balance']
                self._transaction_history = state['transaction_history']
                if 'food_inventory' in state:
                    self._food_inventory = state['food_inventory']
        except FileNotFoundError:
            pass  # Keep default values if file doesn't exist
