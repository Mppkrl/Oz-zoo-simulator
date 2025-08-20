"""
OzZoo - Zoo Simulation Game
Main entry point for the game
"""

from game import Game
import tkinter as tk
from gui import ZooGUI

def main():
    """Main function to start the game"""
    root = tk.Tk()
    game = Game()
    gui = ZooGUI(root, game)
    gui.run()

if __name__ == "__main__":
    main()
