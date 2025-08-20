"""
GUI implementation for OzZoo - Zoo Simulation Game
Implements a comprehensive tkinter-based interface
"""

import tkinter as tk
from tkinter import ttk, messagebox, simpledialog, filedialog
from typing import Dict, Any, Optional
from game import Game, GameObserver
from animal import Animal
from enclosure import Enclosure
from resource_manager import ResourceManager
from exceptions import InsufficientFoodError, IncompatibleSpeciesError
import random

class ZooGUI(GameObserver):
    """Main GUI class for OzZoo game"""
    
    def __init__(self, root: tk.Tk, game: Game):
        self.root = root
        self.game = game
        self.game.add_observer(self)
        
        # Configure main window
        self.root.title("OzZoo - Zoo Simulation Game")
        self.root.geometry("1200x800")
        self.root.configure(bg='#f0f0f0')
        
        # Create main frames
        self.create_main_frames()
        self.create_menu_bar()
        self.create_widgets()
        
        # Initialize display
        self.refresh_display()
    
    def create_main_frames(self):
        """Create the main layout frames"""
        # Top frame for game stats
        self.stats_frame = ttk.Frame(self.root, padding="10")
        self.stats_frame.grid(row=0, column=0, columnspan=2, sticky="ew", padx=5, pady=5)
        
        # Left frame for animals and enclosures
        self.left_frame = ttk.Frame(self.root, padding="10")
        self.left_frame.grid(row=1, column=0, sticky="nsew", padx=5, pady=5)
        
        # Right frame for actions and info
        self.right_frame = ttk.Frame(self.root, padding="10")
        self.right_frame.grid(row=1, column=1, sticky="nsew", padx=5, pady=5)
        
        # Configure grid weights
        self.root.grid_rowconfigure(1, weight=1)
        self.root.grid_columnconfigure(0, weight=1)
        self.root.grid_columnconfigure(1, weight=1)
    
    def create_menu_bar(self):
        """Create the menu bar"""
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        # Game menu
        game_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Game", menu=game_menu)
        game_menu.add_command(label="New Game", command=self.new_game)
        game_menu.add_command(label="Save Game", command=self.save_game)
        game_menu.add_command(label="Load Game", command=self.load_game)
        game_menu.add_separator()
        game_menu.add_command(label="Exit", command=self.root.quit)
        
        # Help menu
        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Help", menu=help_menu)
        help_menu.add_command(label="About", command=self.show_about)
        help_menu.add_command(label="Instructions", command=self.show_instructions)
    
    def create_widgets(self):
        """Create all GUI widgets"""
        # Game stats display
        self.create_stats_display()
        
        # Animals list
        self.create_animals_display()
        
        # Enclosures list
        self.create_enclosures_display()
        
        # Actions panel
        self.create_actions_panel()
        
        # Info display
        self.create_info_display()
        
        # Game log
        self.create_game_log()
    
    def create_stats_display(self):
        """Create the game statistics display"""
        stats_frame = ttk.LabelFrame(self.stats_frame, text="Game Statistics", padding="5")
        stats_frame.pack(fill="x", expand=True)
        
        # Day counter
        self.day_label = ttk.Label(stats_frame, text="Day: 1", font=('Arial', 12, 'bold'))
        self.day_label.grid(row=0, column=0, padx=10)
        
        # Balance display
        self.balance_label = ttk.Label(stats_frame, text="Balance: …", font=('Arial', 12, 'bold'))
        self.balance_label.grid(row=0, column=1, padx=10)
        
        # Score display
        self.score_label = ttk.Label(stats_frame, text="Score: 0", font=('Arial', 12, 'bold'))
        self.score_label.grid(row=0, column=2, padx=10)
        
        # Visitors display
        self.visitors_label = ttk.Label(stats_frame, text="Visitors: 0", font=('Arial', 12, 'bold'))
        self.visitors_label.grid(row=0, column=3, padx=10)
        
        # Next day button
        self.next_day_btn = ttk.Button(stats_frame, text="Next Day", command=self.next_day)
        self.next_day_btn.grid(row=0, column=4, padx=20)
    
    def create_animals_display(self):
        """Create the animals display panel"""
        animals_frame = ttk.LabelFrame(self.left_frame, text="Animals", padding="5")
        animals_frame.pack(fill="both", expand=True, pady=(0, 10))
        
        # Animals listbox with scrollbar
        animals_scroll = ttk.Scrollbar(animals_frame)
        animals_scroll.pack(side="right", fill="y")
        
        self.animals_listbox = tk.Listbox(animals_frame, yscrollcommand=animals_scroll.set, height=15)
        self.animals_listbox.pack(side="left", fill="both", expand=True)
        animals_scroll.config(command=self.animals_listbox.yview)
        
        # Bind double-click to show animal details
        self.animals_listbox.bind('<Double-Button-1>', self.show_animal_details)
    
    def create_enclosures_display(self):
        """Create the enclosures display panel"""
        enclosures_frame = ttk.LabelFrame(self.left_frame, text="Enclosures", padding="5")
        enclosures_frame.pack(fill="both", expand=True)
        
        # Enclosures listbox with scrollbar
        enclosures_scroll = ttk.Scrollbar(enclosures_frame)
        enclosures_scroll.pack(side="right", fill="y")
        
        self.enclosures_listbox = tk.Listbox(enclosures_frame, yscrollcommand=enclosures_scroll.set, height=10)
        self.enclosures_listbox.pack(side="left", fill="both", expand=True)
        enclosures_scroll.config(command=self.enclosures_listbox.yview)
        
        # Bind double-click to show enclosure details
        self.enclosures_listbox.bind('<Double-Button-1>', self.show_enclosure_details)
    
    def create_actions_panel(self):
        """Create the actions panel"""
        actions_frame = ttk.LabelFrame(self.right_frame, text="Actions", padding="5")
        actions_frame.pack(fill="x", pady=(0, 10))
        
        # Buy animal button
        buy_animal_btn = ttk.Button(actions_frame, text="Buy Animal", command=self.buy_animal_dialog)
        buy_animal_btn.pack(fill="x", pady=2)
        
        # Buy food button
        buy_food_btn = ttk.Button(actions_frame, text="Buy Food", command=self.buy_food_dialog)
        buy_food_btn.pack(fill="x", pady=2)
        
        # Feed animal button
        feed_animal_btn = ttk.Button(actions_frame, text="Feed Animal", command=self.feed_animal_dialog)
        feed_animal_btn.pack(fill="x", pady=2)
        
        # Clean enclosure button
        clean_enclosure_btn = ttk.Button(actions_frame, text="Clean Enclosure", command=self.clean_enclosure_dialog)
        clean_enclosure_btn.pack(fill="x", pady=2)
        
        # Place animal button
        place_animal_btn = ttk.Button(actions_frame, text="Place Animal in Enclosure", command=self.place_animal_dialog)
        place_animal_btn.pack(fill="x", pady=2)
        
        # Breed animals button
        breed_animals_btn = ttk.Button(actions_frame, text="Breed Animals", command=self.breed_animal_dialog)
        breed_animals_btn.pack(fill="x", pady=2)
    
    def create_info_display(self):
        """Create the information display panel"""
        info_frame = ttk.LabelFrame(self.right_frame, text="Information", padding="5")
        info_frame.pack(fill="both", expand=True, pady=(0, 10))
        
        # Info text widget with scrollbar
        info_scroll = ttk.Scrollbar(info_frame)
        info_scroll.pack(side="right", fill="y")
        
        self.info_text = tk.Text(info_frame, height=15, width=40, wrap=tk.WORD)
        self.info_text.pack(side="left", fill="both", expand=True)
        info_scroll.config(command=self.info_text.yview)
        
        # Make text widget read-only
        self.info_text.config(state=tk.DISABLED)
    
    def create_game_log(self):
        """Create the game log display"""
        log_frame = ttk.LabelFrame(self.right_frame, text="Game Log", padding="5")
        log_frame.pack(fill="both", expand=True)
        
        # Log text widget with scrollbar
        log_scroll = ttk.Scrollbar(log_frame)
        log_scroll.pack(side="right", fill="y")
        
        self.log_text = tk.Text(log_frame, height=10, width=40, wrap=tk.WORD)
        self.log_text.pack(side="left", fill="both", expand=True)
        log_scroll.config(command=self.log_text.yview)
        
        # Make log widget read-only
        self.log_text.config(state=tk.DISABLED)
    
    def refresh_display(self):
        """Refresh all display elements"""
        state = self.game.get_game_state()
        
        # Update stats
        self.day_label.config(text=f"Day: {state['day']}")
        self.balance_label.config(text=f"Balance: ${state['balance']:,.2f}")
        self.score_label.config(text=f"Score: {state['score']}")
        self.visitors_label.config(text=f"Visitors: {state['visitor_count']}")
        
        # Update animals list
        self.animals_listbox.delete(0, tk.END)
        for animal in self.game.get_animals():
            enclosure_name = animal.enclosure.name if animal.enclosure else "Not placed"
            self.animals_listbox.insert(tk.END, f"{animal.name} ({animal.species}) - {enclosure_name}")
        
        # Update enclosures list
        self.enclosures_listbox.delete(0, tk.END)
        for enclosure in self.game.get_enclosures():
            self.enclosures_listbox.insert(tk.END, f"{enclosure.name} ({enclosure.animal_count}/{enclosure.capacity})")
    
    def update(self, event_type: str, data: Dict[str, Any]) -> None:
        """Handle game state updates from observer pattern"""
        if event_type == "animal_purchased":
            self.log_message(f"Purchased {data['animal'].name} for ${data['price']}")
        elif event_type == "animal_placed":
            self.log_message(f"Placed {data['animal'].name} in {data['enclosure'].name}")
        elif event_type == "day_advanced":
            self.log_message(f"Day {data['day']} completed. Balance: ${data['balance']}")
        elif event_type == "game_over":
            self.handle_game_over(data['reason'])
        
        self.refresh_display()
    
    def log_message(self, message: str):
        """Add message to game log"""
        self.log_text.config(state=tk.NORMAL)
        self.log_text.insert(tk.END, f"{message}\n")
        self.log_text.see(tk.END)
        self.log_text.config(state=tk.DISABLED)
    
    def next_day(self):
        """Advance to next day"""
        report = self.game.next_day()
        self.log_message(f"Day {report['day']} Report:")
        self.log_message(f"  Balance: ${report['balance']:,.2f}")
        self.log_message(f"  Animals: {report['animals']}")
        self.log_message(f"  Enclosures: {report['enclosures']}")
        self.log_message(f"  Score: {report['score']}")
        self.log_message(f"  Visitors: {report['visitor_count']}")
    
    def buy_animal_dialog(self):
        """Show dialog to buy a new animal"""
        dialog = BuyAnimalDialog(self, self.game)
        self.root.wait_window(dialog.dialog)
    
    def buy_food_dialog(self):
        """Show dialog to buy food"""
        dialog = BuyFoodDialog(self.root, self.game)
        self.root.wait_window(dialog.dialog)
    
    def feed_animal_dialog(self):
        """Show dialog to feed an animal"""
        animals = self.game.get_animals()
        if not animals:
            messagebox.showinfo("No Animals", "There are no animals to feed!")
            return
        
        dialog = FeedAnimalDialog(self.root, self.game, animals)
        self.root.wait_window(dialog.dialog)
    
    def clean_enclosure_dialog(self):
        """Show dialog to clean an enclosure"""
        enclosures = self.game.get_enclosures()
        if not enclosures:
            messagebox.showinfo("No Enclosures", "There are no enclosures to clean!")
            return
        
        dialog = CleanEnclosureDialog(self.root, self.game, enclosures)
        self.root.wait_window(dialog.dialog)
    
    def place_animal_dialog(self):
        """Show dialog to place animal in enclosure"""
        animals = [a for a in self.game.get_animals() if a.enclosure is None]
        if not animals:
            messagebox.showinfo("No Animals", "All animals are already in enclosures!")
            return
        
        available_enclosures = self.game.get_available_enclosures()
        if not available_enclosures:
            messagebox.showinfo("No Space", "No enclosures have available space!")
            return
        
        dialog = PlaceAnimalDialog(self.root, self.game, animals, available_enclosures)
        self.root.wait_window(dialog.dialog)
    
    def breed_animal_dialog(self):
        """Show dialog to breed animals"""
        animals = [a for a in self.game.get_animals() if a.can_breed()]
        if len(animals) < 2:
            messagebox.showinfo("Cannot Breed", "Need at least 2 animals that can breed!")
            return
        
        dialog = BreedAnimalDialog(self.root, self.game, animals)
        self.root.wait_window(dialog.dialog)
    
    def show_animal_details(self, event):
        """Show detailed information about selected animal"""
        selection = self.animals_listbox.curselection()
        if selection:
            index = selection[0]
            animals = self.game.get_animals()
            if index < len(animals):
                animal = animals[index]
                self.display_animal_info(animal)
    
    def show_enclosure_details(self, event):
        """Show detailed information about selected enclosure"""
        selection = self.enclosures_listbox.curselection()
        if selection:
            index = selection[0]
            enclosures = self.game.get_enclosures()
            if index < len(enclosures):
                enclosure = enclosures[index]
                self.display_enclosure_info(enclosure)
    
    def display_animal_info(self, animal: Animal):
        """Display detailed animal information"""
        self.info_text.config(state=tk.NORMAL)
        self.info_text.delete(1.0, tk.END)
        
        info = f"""Animal: {animal.name}
Species: {animal.species}
Age: {animal.age} years
Price: ${animal.price:,.2f}

Health: {animal.health}/100
Hunger: {animal.hunger}/100
Happiness: {animal.happiness}/100
Sick: {'Yes' if animal.is_sick else 'No'}

Daily Maintenance: ${animal.daily_maintenance_cost():,.2f}
Food Type: {animal.get_food_type()}
Sound: {animal.make_sound()}

Enclosure: {animal.enclosure.name if animal.enclosure else 'Not placed'}
Welfare Score: {animal.get_welfare_score()}/100"""
        
        self.info_text.insert(tk.END, info)
        self.info_text.config(state=tk.DISABLED)
    
    def display_enclosure_info(self, enclosure: Enclosure):
        """Display detailed enclosure information"""
        self.info_text.config(state=tk.NORMAL)
        self.info_text.delete(1.0, tk.END)
        
        info = f"""Enclosure: {enclosure.name}
Type: {enclosure.enclosure_type}
Capacity: {enclosure.animal_count}/{enclosure.capacity}
Cleanliness: {enclosure.cleanliness_level}/100

Animals:
"""
        
        if enclosure.animals:
            for animal in enclosure.animals:
                info += f"  - {animal.name} ({animal.species})\n"
        else:
            info += "  No animals in this enclosure\n"
        
        self.info_text.insert(tk.END, info)
        self.info_text.config(state=tk.DISABLED)
    
    def new_game(self):
        """Start a new game"""
        if messagebox.askyesno("New Game", "Start a new game? All progress will be lost."):
            self.game = Game()
            self.game.add_observer(self)
            self.refresh_display()
            self.log_text.config(state=tk.NORMAL)
            self.log_text.delete(1.0, tk.END)
            self.log_text.config(state=tk.DISABLED)
            self.log_message("New game started!")
    
    def save_game(self):
        """Save current game state"""
        filename = filedialog.asksaveasfilename(
            defaultextension=".pkl",
            filetypes=[("Pickle files", "*.pkl"), ("All files", "*.*")],
            title="Save Game"
        )
        if filename:
            result = self.game.save_game(filename)
            messagebox.showinfo("Save Game", result)
            self.log_message(result)
    
    def load_game(self):
        """Load saved game state"""
        filename = filedialog.askopenfilename(
            filetypes=[("Pickle files", "*.pkl"), ("All files", "*.*")],
            title="Load Game"
        )
        if filename:
            result = self.game.load_game(filename)
            messagebox.showinfo("Load Game", result)
            self.log_message(result)
            self.refresh_display()
    
    def show_about(self):
        """Show about dialog"""
        messagebox.showinfo("About OzZoo", 
                          "OzZoo - Zoo Simulation Game\n\n"
                          "Version 1.0\n\n"
                          "A comprehensive zoo management simulation game "
                          "built with Python and tkinter.")
    
    def show_instructions(self):
        """Show game instructions"""
        instructions = """How to Play OzZoo:

1. Buy animals using the "Buy Animal" button
2. Place animals in appropriate enclosures
3. Feed animals regularly to maintain their health
4. Clean enclosures to keep animals happy
5. Advance days to earn money from visitors
6. Manage your finances to avoid bankruptcy

Tips:
- Different animals have different costs and requirements
- Keep animals healthy and happy for higher visitor income
- Balance your budget between buying animals and maintenance
- Monitor animal welfare scores for better game performance

Goal: Build the best zoo possible while maintaining financial stability!"""
        
        messagebox.showinfo("Instructions", instructions)
    
    def handle_game_over(self, reason: str):
        """Handle game over condition"""
        reason_messages = {
            "bankruptcy": "You ran out of money!",
            "no_animals": "You have no animals and insufficient funds!",
            "poor_animal_welfare": "Animal welfare has been too poor for too long!"
        }
        message = reason_messages.get(reason, reason)
        messagebox.showerror("Game Over", f"Game Over: {message}\n\nFinal Score: {self.game.get_game_state()['score']}")
    
    def run(self):
        """Start the GUI event loop"""
        self.root.mainloop()


class BuyAnimalDialog:
    """Dialog for buying new animals"""
    
    def __init__(self, parent, game: Game):
        self.game = game
        self.parent_gui = parent  # Store reference to parent GUI
        self.dialog = tk.Toplevel(parent.root)
        self.dialog.title("Buy Animal")
        self.dialog.geometry("400x500")
        self.dialog.transient(parent.root)
        self.dialog.grab_set()
        
        self.create_widgets()
    
    def create_widgets(self):
        """Create dialog widgets"""
        # Animal type selection
        ttk.Label(self.dialog, text="Select Animal Type:").pack(pady=5)
        
        self.animal_type = tk.StringVar()
        animal_types = ["Lion", "Elephant", "Monkey", "Tiger", "Giraffe", 
                       "Bear", "Zebra", "Kangaroo", "Panda", "Eagle", 
                       "Penguin", "Parrot", "Ostrich"]
        
        type_combo = ttk.Combobox(self.dialog, textvariable=self.animal_type, 
                                values=animal_types, state="readonly")
        type_combo.pack(pady=5)
        type_combo.current(0)
        
        # Animal name
        ttk.Label(self.dialog, text="Animal Name:").pack(pady=5)
        self.animal_name = tk.StringVar()
        name_entry = ttk.Entry(self.dialog, textvariable=self.animal_name)
        name_entry.pack(pady=5)
        
        # Animal age
        ttk.Label(self.dialog, text="Age (years):").pack(pady=5)
        self.animal_age = tk.IntVar(value=2)
        age_spinbox = ttk.Spinbox(self.dialog, from_=1, to=20, textvariable=self.animal_age)
        age_spinbox.pack(pady=5)
        
        # Price display
        self.price_label = ttk.Label(self.dialog, text="Price: $0")
        self.price_label.pack(pady=10)
        
        # Update price when type changes
        type_combo.bind('<<ComboboxSelected>>', self.update_price)
        self.update_price()
        
        # Buttons
        button_frame = ttk.Frame(self.dialog)
        button_frame.pack(pady=20)
        
        ttk.Button(button_frame, text="Buy", command=self.buy_animal).pack(side="left", padx=5)
        ttk.Button(button_frame, text="Cancel", command=self.dialog.destroy).pack(side="left", padx=5)
    
    def update_price(self, event=None):
        """Update price display based on selected animal type"""
        animal_type = self.animal_type.get().lower()
        prices = {
            "lion": 5000, "elephant": 8000, "monkey": 1500, "tiger": 6000,
            "giraffe": 4000, "bear": 5500, "zebra": 3000, "kangaroo": 2800,
            "panda": 7000, "eagle": 3000, "penguin": 2500, "parrot": 1200,
            "ostrich": 3500
        }
        price = prices.get(animal_type, 0)
        self.price_label.config(text=f"Price: ${price:,}")
    
    def buy_animal(self):
        """Buy the selected animal"""
        animal_type = self.animal_type.get().strip().lower()
        name = self.animal_name.get().strip()
        age = self.animal_age.get()
        
        if not name:
            messagebox.showerror("Error", "Please enter an animal name!")
            return
        
        result = self.game.buy_animal(animal_type, name, age)
        messagebox.showinfo("Purchase Result", result)
        # Also log to the main window
        if hasattr(self, 'parent_gui'):
            self.parent_gui.log_message(result)
        self.dialog.destroy()


class PlaceAnimalDialog:
    """Dialog for placing animals in enclosures"""
    
    def __init__(self, parent, game: Game, animals, enclosures):
        self.game = game
        self.animals = animals
        self.enclosures = enclosures
        
        self.dialog = tk.Toplevel(parent)
        self.dialog.title("Place Animal in Enclosure")
        self.dialog.geometry("400x300")
        self.dialog.transient(parent)
        self.dialog.grab_set()
        
        self.create_widgets()
    
    def create_widgets(self):
        """Create dialog widgets"""
        # Animal selection
        ttk.Label(self.dialog, text="Select Animal:").pack(pady=5)
        
        self.animal_var = tk.StringVar()
        animal_combo = ttk.Combobox(self.dialog, textvariable=self.animal_var, 
                                  values=[f"{a.name} ({a.species})" for a in self.animals], 
                                  state="readonly")
        animal_combo.pack(pady=5)
        if self.animals:
            animal_combo.current(0)
        
        # Enclosure selection
        ttk.Label(self.dialog, text="Select Enclosure:").pack(pady=5)
        
        self.enclosure_var = tk.StringVar()
        enclosure_combo = ttk.Combobox(self.dialog, textvariable=self.enclosure_var, 
                                     values=[f"{e.name} ({e.animal_count}/{e.capacity})" 
                                           for e in self.enclosures], 
                                     state="readonly")
        enclosure_combo.pack(pady=5)
        if self.enclosures:
            enclosure_combo.current(0)
        
        # Buttons
        button_frame = ttk.Frame(self.dialog)
        button_frame.pack(pady=20)
        
        ttk.Button(button_frame, text="Place", command=self.place_animal).pack(side="left", padx=5)
        ttk.Button(button_frame, text="Cancel", command=self.dialog.destroy).pack(side="left", padx=5)
    
    def place_animal(self):
        """Place the selected animal in the selected enclosure"""
        animal_idx = [f"{a.name} ({a.species})" for a in self.animals].index(self.animal_var.get())
        enclosure_idx = [f"{e.name} ({e.animal_count}/{e.capacity})" 
                        for e in self.enclosures].index(self.enclosure_var.get())
        
        animal = self.animals[animal_idx]
        enclosure = self.enclosures[enclosure_idx]
        
        result = self.game.place_animal_in_enclosure(animal, enclosure)
        messagebox.showinfo("Placement Result", result)
        # Also log to the main window
        if hasattr(self, 'parent_gui'):
            self.parent_gui.log_message(result)
        self.dialog.destroy()


class BuyFoodDialog:
    """Dialog for buying food"""
    
    def __init__(self, parent, game: Game):
        self.game = game
        self.resource_manager = ResourceManager()
        self.dialog = tk.Toplevel(parent)
        self.dialog.title("Buy Food")
        self.dialog.geometry("400x500")
        self.dialog.transient(parent)
        self.dialog.grab_set()
        
        self.create_widgets()
    
    def create_widgets(self):
        """Create dialog widgets"""
        # Food type selection
        ttk.Label(self.dialog, text="Select Food Type:").pack(pady=5)
        
        self.food_type = tk.StringVar()
        food_types = list(self.resource_manager.get_food_inventory().keys())
        
        type_combo = ttk.Combobox(self.dialog, textvariable=self.food_type, 
                                values=food_types, state="readonly")
        type_combo.pack(pady=5)
        if food_types:
            type_combo.current(0)
        
        # Current inventory display
        ttk.Label(self.dialog, text="Current Inventory:").pack(pady=(20, 5))
        
        # Inventory listbox
        inventory_frame = ttk.Frame(self.dialog)
        inventory_frame.pack(pady=5, padx=10, fill="both", expand=True)
        
        inventory_scroll = ttk.Scrollbar(inventory_frame)
        inventory_scroll.pack(side="right", fill="y")
        
        self.inventory_listbox = tk.Listbox(inventory_frame, yscrollcommand=inventory_scroll.set)
        self.inventory_listbox.pack(side="left", fill="both", expand=True)
        inventory_scroll.config(command=self.inventory_listbox.yview)
        
        self.update_inventory_display()
        
        # Quantity
        ttk.Label(self.dialog, text="Quantity:").pack(pady=5)
        self.quantity = tk.IntVar(value=10)
        quantity_spinbox = ttk.Spinbox(self.dialog, from_=1, to=100, textvariable=self.quantity)
        quantity_spinbox.pack(pady=5)
        
        # Cost display
        self.cost_label = ttk.Label(self.dialog, text="Cost: $50")
        self.cost_label.pack(pady=10)
        
        # Update cost when quantity changes
        quantity_spinbox.bind('<KeyRelease>', self.update_cost)
        quantity_spinbox.bind('<<Increment>>', self.update_cost)
        quantity_spinbox.bind('<<Decrement>>', self.update_cost)
        self.update_cost()
        
        # Buttons
        button_frame = ttk.Frame(self.dialog)
        button_frame.pack(pady=20)
        
        ttk.Button(button_frame, text="Buy", command=self.buy_food).pack(side="left", padx=5)
        ttk.Button(button_frame, text="Cancel", command=self.dialog.destroy).pack(side="left", padx=5)
    
    def update_inventory_display(self):
        """Update the inventory display"""
        self.inventory_listbox.delete(0, tk.END)
        inventory = self.resource_manager.get_food_inventory()
        for food_type, quantity in inventory.items():
            self.inventory_listbox.insert(tk.END, f"{food_type}: {quantity} units")
    
    def update_cost(self, event=None):
        """Update cost display"""
        quantity = self.quantity.get()
        cost = quantity * 5.0
        self.cost_label.config(text=f"Cost: ${cost:.2f}")
    
    def buy_food(self):
        """Buy the selected food"""
        food_type = self.food_type.get()
        quantity = self.quantity.get()
        
        if not food_type:
            messagebox.showerror("Error", "Please select a food type!")
            return
        
        try:
            self.resource_manager.buy_food(food_type, quantity)
            result = f"Successfully purchased {quantity} units of {food_type}"
            messagebox.showinfo("Purchase Result", result)
            self.update_inventory_display()
        except Exception as e:
            messagebox.showerror("Error", str(e))


class FeedAnimalDialog:
    """Dialog for feeding animals"""
    
    def __init__(self, parent, game: Game, animals):
        self.game = game
        self.animals = animals
        self.parent_gui = parent.master if hasattr(parent, 'master') else None
        
        self.dialog = tk.Toplevel(parent)
        self.dialog.title("Feed Animal")
        self.dialog.geometry("400x300")
        self.dialog.transient(parent)
        self.dialog.grab_set()
        
        self.create_widgets()
    
    def create_widgets(self):
        """Create dialog widgets"""
        # Animal selection
        ttk.Label(self.dialog, text="Select Animal:").pack(pady=5)
        
        self.animal_var = tk.StringVar()
        animal_combo = ttk.Combobox(self.dialog, textvariable=self.animal_var, 
                                  values=[f"{a.name} ({a.species}) - Needs: {a.get_food_type()}" for a in self.animals], 
                                  state="readonly")
        animal_combo.pack(pady=5)
        if self.animals:
            animal_combo.current(0)
        
        # Food type selection (auto-filled based on animal)
        ttk.Label(self.dialog, text="Food Type:").pack(pady=5)
        self.food_type_var = tk.StringVar()
        self.food_type_entry = ttk.Entry(self.dialog, textvariable=self.food_type_var, state="readonly")
        self.food_type_entry.pack(pady=5)
        
        # Update food type when animal changes
        animal_combo.bind('<<ComboboxSelected>>', self.update_food_type)
        self.update_food_type()
        
        # Buttons
        button_frame = ttk.Frame(self.dialog)
        button_frame.pack(pady=20)
        
        ttk.Button(button_frame, text="Feed", command=self.feed_animal).pack(side="left", padx=5)
        ttk.Button(button_frame, text="Cancel", command=self.dialog.destroy).pack(side="left", padx=5)
    
    def update_food_type(self, event=None):
        """Update food type based on selected animal"""
        if self.animals:
            animal_idx = 0
            try:
                selected_text = self.animal_var.get()
                if selected_text:
                    # Find the animal index from the combo box selection
                    for i, animal in enumerate(self.animals):
                        if f"{animal.name} ({animal.species})" in selected_text:
                            animal_idx = i
                            break
            except:
                pass
            
            if animal_idx < len(self.animals):
                food_type = self.animals[animal_idx].get_food_type()
                self.food_type_var.set(food_type)
    
    def feed_animal(self):
        """Feed the selected animal"""
        try:
            selected_text = self.animal_var.get()
            animal = None
            
            for a in self.animals:
                if f"{a.name} ({a.species})" in selected_text:
                    animal = a
                    break
            
            if not animal:
                messagebox.showerror("Error", "Please select an animal!")
                return
            
            food_type = self.food_type_var.get()
            result = self.game.feed_animal(animal, food_type)
            messagebox.showinfo("Feeding Result", result)
            
            # Log to main window
            if self.parent_gui and hasattr(self.parent_gui, 'log_message'):
                self.parent_gui.log_message(result)
            
            self.dialog.destroy()
            
        except Exception as e:
            messagebox.showerror("Error", str(e))


class CleanEnclosureDialog:
    """Dialog for cleaning enclosures"""
    
    def __init__(self, parent, game: Game, enclosures):
        self.game = game
        self.enclosures = enclosures
        self.parent_gui = parent.master if hasattr(parent, 'master') else None
        
        self.dialog = tk.Toplevel(parent)
        self.dialog.title("Clean Enclosure")
        self.dialog.geometry("400x200")
        self.dialog.transient(parent)
        self.dialog.grab_set()
        
        self.create_widgets()
    
    def create_widgets(self):
        """Create dialog widgets"""
        # Enclosure selection
        ttk.Label(self.dialog, text="Select Enclosure:").pack(pady=5)
        
        self.enclosure_var = tk.StringVar()
        enclosure_combo = ttk.Combobox(self.dialog, textvariable=self.enclosure_var, 
                                     values=[f"{e.name} - Cleanliness: {e.cleanliness_level}%" for e in self.enclosures], 
                                     state="readonly")
        enclosure_combo.pack(pady=5)
        if self.enclosures:
            enclosure_combo.current(0)
        
        # Cost display
        ttk.Label(self.dialog, text="Cost: $50.00").pack(pady=10)
        
        # Buttons
        button_frame = ttk.Frame(self.dialog)
        button_frame.pack(pady=20)
        
        ttk.Button(button_frame, text="Clean", command=self.clean_enclosure).pack(side="left", padx=5)
        ttk.Button(button_frame, text="Cancel", command=self.dialog.destroy).pack(side="left", padx=5)
    
    def clean_enclosure(self):
        """Clean the selected enclosure"""
        try:
            selected_text = self.enclosure_var.get()
            enclosure = None
            
            for e in self.enclosures:
                if e.name in selected_text:
                    enclosure = e
                    break
            
            if not enclosure:
                messagebox.showerror("Error", "Please select an enclosure!")
                return
            
            result = self.game.clean_enclosure(enclosure)
            messagebox.showinfo("Cleaning Result", result)
            
            # Log to main window
            if self.parent_gui and hasattr(self.parent_gui, 'log_message'):
                self.parent_gui.log_message(result)
            
            self.dialog.destroy()
            
        except Exception as e:
            messagebox.showerror("Error", str(e))


class BreedAnimalDialog:
    """Dialog for breeding animals"""
    
    def __init__(self, parent, game: Game, animals):
        self.game = game
        self.animals = animals
        self.parent_gui = parent.master if hasattr(parent, 'master') else None
        
        self.dialog = tk.Toplevel(parent)
        self.dialog.title("Breed Animals")
        self.dialog.geometry("500x400")
        self.dialog.transient(parent)
        self.dialog.grab_set()
        
        self.create_widgets()
    
    def create_widgets(self):
        """Create dialog widgets"""
        # First animal selection
        ttk.Label(self.dialog, text="Select First Animal:").pack(pady=5)
        
        self.animal1_var = tk.StringVar()
        animal1_combo = ttk.Combobox(self.dialog, textvariable=self.animal1_var, 
                                   values=[f"{a.name} ({a.species}) - Health: {a.health}, Happiness: {a.happiness}" for a in self.animals], 
                                   state="readonly")
        animal1_combo.pack(pady=5)
        if self.animals:
            animal1_combo.current(0)
        
        # Second animal selection
        ttk.Label(self.dialog, text="Select Second Animal:").pack(pady=5)
        
        self.animal2_var = tk.StringVar()
        animal2_combo = ttk.Combobox(self.dialog, textvariable=self.animal2_var, 
                                   values=[f"{a.name} ({a.species}) - Health: {a.health}, Happiness: {a.happiness}" for a in self.animals], 
                                   state="readonly")
        animal2_combo.pack(pady=5)
        if len(self.animals) > 1:
            animal2_combo.current(1)
        
        # Breeding info
        info_text = """Breeding Requirements:
- Both animals must be the same species
- Both animals must be healthy (Health ≥ 70)
- Both animals must be happy (Happiness ≥ 60)
- Both animals must not be too hungry (Hunger ≤ 40)
- Both animals must be in the same enclosure
- Breeding costs $200
- Success rate: 60%"""
        
        info_label = ttk.Label(self.dialog, text=info_text, justify="left")
        info_label.pack(pady=10)
        
        # Buttons
        button_frame = ttk.Frame(self.dialog)
        button_frame.pack(pady=20)
        
        ttk.Button(button_frame, text="Breed", command=self.breed_animals).pack(side="left", padx=5)
        ttk.Button(button_frame, text="Cancel", command=self.dialog.destroy).pack(side="left", padx=5)
    
    def breed_animals(self):
        """Breed the selected animals"""
        try:
            # Find selected animals
            animal1 = None
            animal2 = None
            
            selected1 = self.animal1_var.get()
            selected2 = self.animal2_var.get()
            
            for a in self.animals:
                if f"{a.name} ({a.species})" in selected1:
                    animal1 = a
                if f"{a.name} ({a.species})" in selected2:
                    animal2 = a
            
            if not animal1 or not animal2:
                messagebox.showerror("Error", "Please select both animals!")
                return
            
            if animal1 == animal2:
                messagebox.showerror("Error", "Cannot breed an animal with itself!")
                return
            
            result = self.game.breed_animals(animal1, animal2)
            messagebox.showinfo("Breeding Result", result)
            
            # Log to main window
            if self.parent_gui and hasattr(self.parent_gui, 'log_message'):
                self.parent_gui.log_message(result)
            
            self.dialog.destroy()
            
        except Exception as e:
            messagebox.showerror("Error", str(e))
