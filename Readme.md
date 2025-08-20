# OzZoo – Tutorial & Design Guide (Enhanced)

**Version 1.0 · Prepared for final submission**

## Getting Started
1. Ensure Python 3.x is installed.
2. Run the game: `python main.py`
3. The Tkinter GUI will open with panels for Stats, Animals, Enclosures, Actions, Info, and Log.

## How to Play
1. **Buy Animal** → pick a species, name, age, and purchase.
2. **Place Animal in Enclosure** → choose a compatible enclosure (type & capacity).
3. **Feed Animal** → feed with the correct food type to reduce hunger and raise happiness.
4. **Clean Enclosure** → maintain cleanliness to avoid welfare penalties.
5. **Breed Animals** → if two animals of the same species meet health/happiness/hunger conditions in the same enclosure.
6. **Ticket Price** (slider) → adjust price for revenue vs visitor count.
7. **Next Day** → progress the simulation: visitors/income, animal/enclosure updates, events, costs, and score.

## Core Systems

### Animals & Welfare
- Tracks *hunger*, *health*, *happiness*, and *sickness*.
- Daily updates increase hunger and can lower health/happiness if neglected.
- Encapsulation helpers ensure 0–100 bounds are respected.

### Enclosures
- Capacity and habitat compatibility (e.g., Savanna for Lion/Zebra/Giraffe).
- Cleanliness decays daily; dirty enclosures reduce animal happiness.

### Resources & Finances
- **ResourceManager** (Singleton) tracks balance, income/expenses, and food inventory.
- Buy food types; feeding consumes inventory (friendly GUI errors if insufficient).

### Visitors, Ticket Price & Income
- Visitor interest rises with animal count, welfare, and cleanliness.
- Ticket price has mild negative elasticity: higher price yields more revenue per visitor but fewer visitors.

### Events
- **Heatwave** (10%): extra cleanliness decay for the day.
- **School Holiday** (10%): ~+20% visitors for the day.
- **Vet Visit** (5%): a random animal gets a small health/happiness boost.

### Scoring
- Score reflects: animals owned, welfare, species variety, and current balance.

## Design Patterns Used

### Observer
*Intent:* decouple game logic from UI. The `Game` notifies `ZooGUI` via a lightweight `GameObserver` interface when purchases happen, days advance, or game-over occurs.

### Factory
*Intent:* centralised construction for animal subclasses (e.g., `"lion"` → `Lion`).

### Singleton
*Intent:* one shared source of truth for money and inventory (`ResourceManager`).

## UML Overview
See: **ozzoo_uml.png** (exported with this pack).

## Error Handling
- Custom exceptions: insufficient funds/food, capacity exceeded, incompatible species.
- GUI actions surface friendly error dialogs rather than crashing.

## Tips for Success
- Keep animals fed and enclosures clean to maintain welfare and income.
- Balance ticket price—avoid extremes that crater visitors or revenue.
- Breed when conditions are optimal; invest the proceeds back into care.

## Credits
Built with Python and Tkinter. Documentation and code were enhanced with AI assistance; final decisions, refactors and balancing were authored and reviewed by the developer.