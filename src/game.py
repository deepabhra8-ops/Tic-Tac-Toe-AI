from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

Player = Literal["X", "O"]
Cell = Literal["X", "O", ""]


WIN_LINES: tuple[tuple[int, int, int], ...] = (
    (0, 1, 2),
    (3, 4, 5),
    (6, 7, 8),
    (0, 3, 6),
    (1, 4, 7),
    (2, 5, 8),
    (0, 4, 8),
    (2, 4, 6),
)


@dataclass
class GameState:
    board: list[Cell]
    turn: Player
    winner: Player | None
    draw: bool

    @classmethod
    def new(cls) -> "GameState":
        return cls(board=[""] * 9, turn="X", winner=None, draw=False)

    def can_play(self) -> bool:
        return self.winner is None and not self.draw

    def apply_move(self, player: Player, index: int) -> str | None:
        if not self.can_play():
            return "Game is over."
        if player != self.turn:
            return f"It is {self.turn}'s turn."
        if index < 0 or index > 8:
            return "Invalid cell."
        if self.board[index] != "":
            return "Cell is already taken."

        self.board[index] = player
        self._recompute_outcome()
        if self.can_play():
            self.turn = "O" if self.turn == "X" else "X"
        return None

    def reset(self) -> None:
        self.board = [""] * 9
        self.turn = "X"
        self.winner = None
        self.draw = False

    def _recompute_outcome(self) -> None:
        for a, b, c in WIN_LINES:
            if self.board[a] and self.board[a] == self.board[b] == self.board[c]:
                self.winner = self.board[a]  # type: ignore[assignment]
                self.draw = False
                return
        if all(cell != "" for cell in self.board):
            self.winner = None
            self.draw = True

