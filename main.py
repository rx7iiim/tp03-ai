"""
main.py – Entry point for Connect Four.
         Manages difficulty selection, turn order, and the game loop.
"""

from board  import Board, PLAYER, AI
from players import HumanPlayer, AIPlayer


# ─────────────────────────────────────────────
# Helpers
# ─────────────────────────────────────────────

BANNER = r"""
  ╔══════════════════════════════════════╗
  ║         C O N N E C T   F O U R      ║
  ║      Minimax + Alpha-Beta Pruning    ║
  ╚══════════════════════════════════════╝
"""

DIFFICULTY_MENU = """
  Select AI difficulty:
    [1] Beginner     (depth 1-2  | basic heuristic)
    [2] Intermediate (depth 3-4  | positional heuristic)
    [3] Advanced     (depth 5+   | strategic + iterative deepening)
"""

ORDER_MENU = """
  Who goes first?
    [1] Human (you go first)
    [2] AI    (AI goes first)
"""


def pick_difficulty():
    choices = {"1": "beginner", "2": "intermediate", "3": "advanced"}
    while True:
        print(DIFFICULTY_MENU)
        ch = input("  Enter choice (1/2/3): ").strip()
        if ch in choices:
            return choices[ch]
        print("  ✗ Invalid choice.")


def pick_order():
    while True:
        print(ORDER_MENU)
        ch = input("  Enter choice (1/2): ").strip()
        if ch in ("1", "2"):
            return ch == "1"          # True → human first
        print("  ✗ Invalid choice.")


def play_again():
    return input("\n  Play again? (y/n): ").strip().lower().startswith("y")


# ─────────────────────────────────────────────
# Main game loop
# ─────────────────────────────────────────────

def run_game(level, human_first):
    board = Board()

    human = HumanPlayer(PLAYER)
    ai    = AIPlayer(AI, level)

    if human_first:
        turns = [human, ai]
        print(f"\n  You are \033[94m●\033[0m (Blue).  AI is \033[91m●\033[0m (Red).")
    else:
        turns = [ai, human]
        print(f"\n  AI is \033[91m●\033[0m (Red).  You are \033[94m●\033[0m (Blue).")

    print()
    board.display()

    while True:
        for current in turns:
            # Get move
            col = current.get_move(board)

            # Apply move
            board.drop_disc(col, current.piece)
            board.display()

            # Check terminal states
            if board.check_winner(current.piece):
                if isinstance(current, HumanPlayer):
                    print("  🎉  Congratulations – YOU WIN!\n")
                else:
                    print(f"  🤖  {current.name} wins! Better luck next time.\n")
                return

            if board.is_draw():
                print("  🤝  It's a draw!\n")
                return


# ─────────────────────────────────────────────
# Entry point
# ─────────────────────────────────────────────

def main():
    print(BANNER)

    while True:
        level       = pick_difficulty()
        human_first = pick_order()

        run_game(level, human_first)

        if not play_again():
            print("\n  Thanks for playing Connect Four!  👋\n")
            break


if __name__ == "__main__":
    main()
