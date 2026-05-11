from __future__ import annotations

import random
from dataclasses import dataclass

from src.game import GameState, Player, WIN_LINES


def available_moves(board: list[str]) -> list[int]:
    return [i for i, c in enumerate(board) if c == ""]


def pick_random_move(state: GameState) -> int | None:
    moves = available_moves(state.board)
    return random.choice(moves) if moves else None


@dataclass(frozen=True)
class _Score:
    value: int
    move: int | None


def pick_move_for_level(state: GameState, ai: Player, level: int) -> int | None:
    """
    Level 1: random
    Level 2: mostly random + win/block
    Level 3: win/block + priorities + shallow minimax
    Level 4: deeper minimax + rare mistakes
    Level 5: full minimax (perfect)
    """
    level = max(1, min(5, int(level)))
    if not state.can_play() or state.turn != ai:
        return None

    if level == 1:
        return pick_random_move(state)

    if level == 2:
        # Beginner: often random, but doesn't miss immediate win/blocks.
        if random.random() < 0.70:
            return pick_random_move(state)
        move = _pick_win_or_block(state.board, ai)
        return move if move is not None else pick_random_move(state)

    if level == 3:
        # Intermediate: takes tactics and prefers good squares; occasional blunders.
        move = _pick_win_or_block(state.board, ai)
        if move is not None:
            return move
        if random.random() < 0.15:
            return pick_random_move(state)
        scored = _score_moves(state.board, turn=state.turn, ai=ai, depth=3)
        return _pick_weighted_near_best(scored, best_bias=0.70)

    if level == 4:
        # Advanced: deeper search; very rare mistake.
        if random.random() < 0.03:
            return pick_random_move(state)
        scored = _score_moves(state.board, turn=state.turn, ai=ai, depth=7)
        return _pick_weighted_near_best(scored, best_bias=0.92)

    # Level 5: perfect play (full minimax)
    scored = _score_moves(state.board, turn=state.turn, ai=ai, depth=None)
    if not scored:
        return None
    scored.sort(key=lambda item: item[1], reverse=True)
    return scored[0][0]


def pick_best_move_minimax(state: GameState, ai: Player) -> int | None:
    if not state.can_play():
        return None
    if state.turn != ai:
        return None

    result = _minimax(state.board[:], turn=state.turn, ai=ai, depth=None)
    return result.move


def _winner(board: list[str]) -> str | None:
    for a, b, c in WIN_LINES:
        if board[a] and board[a] == board[b] == board[c]:
            return board[a]
    return None


def _pick_win_or_block(board: list[str], ai: Player) -> int | None:
    opponent: Player = "O" if ai == "X" else "X"
    moves = available_moves(board)
    for move in moves:
        board[move] = ai
        if _winner(board) == ai:
            board[move] = ""
            return move
        board[move] = ""
    for move in moves:
        board[move] = opponent
        if _winner(board) == opponent:
            board[move] = ""
            return move
        board[move] = ""
    return None


def _heuristic(board: list[str], ai: Player) -> int:
    opponent: Player = "O" if ai == "X" else "X"
    # Encourage:
    # - lines with 2-in-a-row and an empty
    # - center/corners
    score = 0
    for a, b, c in WIN_LINES:
        line = [board[a], board[b], board[c]]
        ai_count = line.count(ai)
        opp_count = line.count(opponent)
        empty_count = line.count("")
        if opp_count == 0:
            if ai_count == 2 and empty_count == 1:
                score += 4
            elif ai_count == 1 and empty_count == 2:
                score += 1
        if ai_count == 0:
            if opp_count == 2 and empty_count == 1:
                score -= 4
            elif opp_count == 1 and empty_count == 2:
                score -= 1

    if board[4] == ai:
        score += 1
    elif board[4] == opponent:
        score -= 1
    for idx in (0, 2, 6, 8):
        if board[idx] == ai:
            score += 1
        elif board[idx] == opponent:
            score -= 1
    return score


def _score_moves(board: list[str], turn: Player, ai: Player, depth: int | None) -> list[tuple[int, int]]:
    moves = available_moves(board)
    if not moves:
        return []
    next_turn: Player = "O" if turn == "X" else "X"
    scored: list[tuple[int, int]] = []
    for move in moves:
        board[move] = turn
        next_depth = None if depth is None else max(0, depth - 1)
        score = _minimax(board, next_turn, ai, depth=next_depth, ply=1).value
        board[move] = ""
        scored.append((move, score))
    return scored


def _minimax(board: list[str], turn: Player, ai: Player, depth: int | None, ply: int) -> _Score:
    winner = _winner(board)
    if winner is not None:
        # Prefer faster wins and slower losses.
        return _Score((10 - ply) if winner == ai else (ply - 10), None)
    moves = available_moves(board)
    if not moves:
        return _Score(0, None)

    if depth == 0:
        return _Score(_heuristic(board, ai), None)

    maximizing = turn == ai
    best = _Score(-10_000 if maximizing else 10_000, None)
    next_turn: Player = "O" if turn == "X" else "X"

    for move in moves:
        board[move] = turn
        next_depth = None if depth is None else max(0, depth - 1)
        score = _minimax(board, next_turn, ai, depth=next_depth, ply=ply + 1)
        board[move] = ""

        candidate = _Score(score.value, move)
        if maximizing:
            if candidate.value > best.value:
                best = candidate
        else:
            if candidate.value < best.value:
                best = candidate

        # Prune when we've found a guaranteed best outcome.
        if maximizing and best.value >= 9:
            break
        if (not maximizing) and best.value <= -9:
            break

    return best


def _pick_weighted_near_best(scored: list[tuple[int, int]], best_bias: float) -> int | None:
    if not scored:
        return None
    scored.sort(key=lambda item: item[1], reverse=True)
    best_score = scored[0][1]
    # Keep moves within a small margin of the best.
    candidates = [m for m in scored if m[1] >= best_score - 2]
    if len(candidates) == 1:
        return candidates[0][0]

    # Weighted: best gets `best_bias`, remainder shares the rest.
    best_move = candidates[0][0]
    if random.random() < best_bias:
        return best_move
    return random.choice([m for m, _ in candidates[1:]]) if len(candidates) > 1 else best_move
