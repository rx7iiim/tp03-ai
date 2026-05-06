"""
heuristic.py – Board evaluation functions scaled by difficulty level.

Difficulty levels:
  beginner     – only checks immediate wins / blocks
  intermediate – scores runs of 2 and 3; values the centre column
  advanced     – full strategic evaluation (threats, connectivity, centre weight)
"""

from board import ROWS, COLS, EMPTY, PLAYER, AI

# ─────────────────────────────────────────────
# Low-level window scorer (used by all levels)
# ─────────────────────────────────────────────

def _score_window(window, piece, level):
    """
    Score a 4-cell window in favour of 'piece'.
    Weights grow with difficulty level.
    """
    opp = PLAYER if piece == AI else AI

    ai_count  = window.count(piece)
    opp_count = window.count(opp)
    empty     = window.count(EMPTY)

    score = 0

    # ── Winning / blocking ──────────────────────────────────────────────
    if ai_count == 4:
        score += 100_000
    elif opp_count == 4:
        score -= 100_000

    if level == "beginner":
        # Only care about immediate wins/blocks
        return score

    # ── Intermediate: runs of 2 and 3 ──────────────────────────────────
    if ai_count == 3 and empty == 1:
        score += 50
    if ai_count == 2 and empty == 2:
        score += 10
    if opp_count == 3 and empty == 1:
        score -= 80          # block opponent's near-win
    if opp_count == 2 and empty == 2:
        score -= 5

    if level == "intermediate":
        return score

    # ── Advanced: extra threat weights ─────────────────────────────────
    if ai_count == 3 and empty == 1:
        score += 20          # additional bonus on top of intermediate
    if opp_count == 3 and empty == 1:
        score -= 30          # be even more defensive
    if ai_count == 2 and empty == 2:
        score += 5

    return score


# ─────────────────────────────────────────────
# Public API
# ─────────────────────────────────────────────

def evaluate_board(board, piece, level):
    """
    Return a scalar score for the full board from 'piece's perspective.
    Higher is better for 'piece'.
    """
    score = 0

    # ── Centre column bonus ─────────────────────────────────────────────
    if level in ("intermediate", "advanced"):
        centre_col = [board.grid[r][COLS // 2] for r in range(ROWS)]
        score += centre_col.count(piece) * (4 if level == "advanced" else 3)

    # ── Horizontal windows ──────────────────────────────────────────────
    for r in range(ROWS):
        for c in range(COLS - 3):
            window = [board.grid[r][c + i] for i in range(4)]
            score += _score_window(window, piece, level)

    # ── Vertical windows ────────────────────────────────────────────────
    for r in range(ROWS - 3):
        for c in range(COLS):
            window = [board.grid[r + i][c] for i in range(4)]
            score += _score_window(window, piece, level)

    # ── Diagonal ↘ ──────────────────────────────────────────────────────
    for r in range(ROWS - 3):
        for c in range(COLS - 3):
            window = [board.grid[r + i][c + i] for i in range(4)]
            score += _score_window(window, piece, level)

    # ── Diagonal ↙ ──────────────────────────────────────────────────────
    for r in range(ROWS - 3):
        for c in range(3, COLS):
            window = [board.grid[r + i][c - i] for i in range(4)]
            score += _score_window(window, piece, level)

    # ── Advanced: secondary centre columns ─────────────────────────────
    if level == "advanced":
        for adj in (COLS // 2 - 1, COLS // 2 + 1):
            col_vals = [board.grid[r][adj] for r in range(ROWS)]
            score += col_vals.count(piece) * 2

    return score
