"""
players.py – HumanPlayer and AIPlayer classes.
"""

from board import COLS
from minimax import get_best_move


class HumanPlayer:
    def __init__(self, piece):
        self.piece = piece
        self.name  = "Human"

    def get_move(self, board, **_kwargs):
        """Prompt the human for a valid column (1-indexed)."""
        while True:
            try:
                col = int(input("  Your turn – choose a column (1-7): ")) - 1
                if board.is_valid_column(col):
                    return col
                else:
                    print("  ✗  Column is full or out of range. Try again.")
            except ValueError:
                print("  ✗  Please enter a number between 1 and 7.")


class AIPlayer:
    def __init__(self, piece, level="intermediate"):
        self.piece = piece
        self.level = level
        self.name  = f"AI ({level.capitalize()})"

    def get_move(self, board, time_limit=5.0):
        """Use Minimax (+ IDDFS for advanced) to pick the best column."""
        print(f"  {self.name} is thinking…", end="", flush=True)
        col = get_best_move(board, self.level, time_limit)
        print(f"\r  {self.name} plays column {col + 1}          ")
        return col
