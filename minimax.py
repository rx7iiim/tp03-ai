"""
minimax.py – Minimax algorithm with Alpha-Beta pruning.
             Advanced difficulty also uses Iterative Deepening (IDDFS).
"""

import math
import time

from board import PLAYER, AI
from heuristic import evaluate_board


# ─────────────────────────────────────────────
# Core Minimax  (alpha-beta)
# ─────────────────────────────────────────────

def minimax(board, depth, alpha, beta, maximising, level):
    """
    Recursively compute the best score.

    Returns (score, best_column).
    """
    valid_cols = board.get_valid_columns()
    terminal   = board.is_terminal()

    # ── Base cases ──────────────────────────────────────────────────────
    if terminal:
        if board.check_winner(AI):
            return (10_000_000 + depth, None)   # win sooner → higher value
        elif board.check_winner(PLAYER):
            return (-10_000_000 - depth, None)
        else:
            return (0, None)                     # draw

    if depth == 0:
        return (evaluate_board(board, AI, level), None)

    # ── Column ordering: prefer centre columns (simple move ordering) ───
    ordered = sorted(valid_cols, key=lambda c: -abs(c - 3))

    if maximising:
        best_score = -math.inf
        best_col   = ordered[0]

        for col in ordered:
            board.drop_disc(col, AI)
            score, _ = minimax(board, depth - 1, alpha, beta, False, level)
            board.undo_disc(col)

            if score > best_score:
                best_score = score
                best_col   = col

            alpha = max(alpha, best_score)
            if alpha >= beta:
                break        # β cut-off

        return (best_score, best_col)

    else:  # minimising
        best_score = math.inf
        best_col   = ordered[0]

        for col in ordered:
            board.drop_disc(col, PLAYER)
            score, _ = minimax(board, depth - 1, alpha, beta, True, level)
            board.undo_disc(col)

            if score < best_score:
                best_score = score
                best_col   = col

            beta = min(beta, best_score)
            if alpha >= beta:
                break        # α cut-off

        return (best_score, best_col)


# ─────────────────────────────────────────────
# Iterative Deepening entry point (advanced)
# ─────────────────────────────────────────────

def iterative_deepening(board, time_limit, level):
    """
    Search with increasing depth until time_limit (seconds) is exhausted.
    Returns the best column found.
    """
    start     = time.time()
    best_col  = board.get_valid_columns()[0]
    depth     = 1

    while True:
        elapsed = time.time() - start
        if elapsed >= time_limit:
            break

        _, col = minimax(board, depth, -math.inf, math.inf, True, level)

        if col is not None:
            best_col = col

        depth += 1

        # Safety cap – no point going deeper than board cells
        if depth > 42:
            break

    return best_col


# ─────────────────────────────────────────────
# Unified "get best move" function
# ─────────────────────────────────────────────

LEVEL_DEPTH = {
    "beginner":     2,
    "intermediate": 4,
    "advanced":     6,   # starting depth for IDDFS
}

def get_best_move(board, level, time_limit=5.0):
    """
    Return the best column for the AI.
    Advanced difficulty uses iterative deepening; others use fixed depth.
    """
    if level == "advanced":
        return iterative_deepening(board, time_limit, level)

    depth = LEVEL_DEPTH[level]
    _, col = minimax(board, depth, -math.inf, math.inf, True, level)
    return col
