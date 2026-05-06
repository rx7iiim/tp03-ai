"""
board.py – 6×7 Connect Four board: representation, move validation, win/draw checks.
"""

ROWS = 6
COLS = 7
EMPTY = 0
PLAYER = 1   # Human
AI     = 2   # Computer


class Board:
    def __init__(self):
        # Row 0 is the TOP of the visual grid; row 5 is the BOTTOM.
        self.grid = [[EMPTY] * COLS for _ in range(ROWS)]

    # ------------------------------------------------------------------ #
    # Display
    # ------------------------------------------------------------------ #
    def display(self):
        symbols = {EMPTY: ".", PLAYER: "\033[94m●\033[0m", AI: "\033[91m●\033[0m"}
        print("\n  " + "  ".join(str(c + 1) for c in range(COLS)))
        print("  " + "─" * (COLS * 3 - 1))
        for row in self.grid:
            print("| " + "  ".join(symbols[cell] for cell in row) + " |")
        print("  " + "─" * (COLS * 3 - 1))
        print()

    # ------------------------------------------------------------------ #
    # Move mechanics
    # ------------------------------------------------------------------ #
    def get_valid_columns(self):
        """Return list of columns that still have space."""
        return [c for c in range(COLS) if self.grid[0][c] == EMPTY]

    def is_valid_column(self, col):
        return 0 <= col < COLS and self.grid[0][col] == EMPTY

    def drop_disc(self, col, piece):
        """Place disc in the lowest available row of the column."""
        for row in range(ROWS - 1, -1, -1):
            if self.grid[row][col] == EMPTY:
                self.grid[row][col] = piece
                return row
        return -1  # should never reach here if validated first

    def undo_disc(self, col):
        """Remove the topmost disc in a column (for minimax backtracking)."""
        for row in range(ROWS):
            if self.grid[row][col] != EMPTY:
                self.grid[row][col] = EMPTY
                return

    # ------------------------------------------------------------------ #
    # Terminal checks
    # ------------------------------------------------------------------ #
    def check_winner(self, piece):
        """Return True if 'piece' has four in a row anywhere."""
        # Horizontal
        for r in range(ROWS):
            for c in range(COLS - 3):
                if all(self.grid[r][c + i] == piece for i in range(4)):
                    return True
        # Vertical
        for r in range(ROWS - 3):
            for c in range(COLS):
                if all(self.grid[r + i][c] == piece for i in range(4)):
                    return True
        # Diagonal ↘
        for r in range(ROWS - 3):
            for c in range(COLS - 3):
                if all(self.grid[r + i][c + i] == piece for i in range(4)):
                    return True
        # Diagonal ↙
        for r in range(ROWS - 3):
            for c in range(3, COLS):
                if all(self.grid[r + i][c - i] == piece for i in range(4)):
                    return True
        return False

    def is_draw(self):
        return len(self.get_valid_columns()) == 0

    def is_terminal(self):
        return self.check_winner(PLAYER) or self.check_winner(AI) or self.is_draw()

    # ------------------------------------------------------------------ #
    # Convenience: deep copy for minimax
    # ------------------------------------------------------------------ #
    def copy(self):
        new_board = Board()
        new_board.grid = [row[:] for row in self.grid]
        return new_board
