from __future__ import annotations

import logging

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QComboBox,
    QGroupBox,
    QHBoxLayout,
    QLabel,
    QMessageBox,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from src.ai import pick_move_for_level
from src.board_widget import BoardWidget
from src.game import GameState, Player


class CpuPanel(QWidget):
    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self._logger = logging.getLogger(__name__)
        self._status = QLabel("You are X. Click a cell to play.")
        self._status.setWordWrap(True)
        self._status.setObjectName("statusLabel")
        self._status.setTextFormat(Qt.TextFormat.RichText)

        self._level = QComboBox()
        for level in range(1, 6):
            self._level.addItem(f"Level {level}", level)
        self._level.setCurrentIndex(2)
        self._level.setObjectName("levelCombo")

        self._reset_btn = QPushButton("Reset")
        self._board_widget = BoardWidget()

        header = QGroupBox("Match Settings")
        header_layout = QHBoxLayout()
        header_layout.addWidget(self._level, 1)
        header_layout.addWidget(self._reset_btn, 0)
        header.setLayout(header_layout)

        layout = QVBoxLayout()
        layout.addWidget(header)
        layout.addWidget(self._status)
        layout.addStretch(1)
        layout.addWidget(self._board_widget, alignment=Qt.AlignmentFlag.AlignHCenter)
        layout.addStretch(1)
        self.setLayout(layout)

        self._state = GameState.new()
        self._human: Player = "X"
        self._ai: Player = "O"

        self._reset_btn.clicked.connect(self.reset)
        self._board_widget.cell_clicked.connect(self._on_cell_clicked)
        self._level.currentIndexChanged.connect(lambda _: self._render())

        self._render()

    def reset(self) -> None:
        try:
            self._state.reset()
            self._render()
        except Exception:
            self._logger.exception("CPU reset failed")
            QMessageBox.critical(self, "Tic Tac Toe", "Reset failed. See logs for details.")

    def _on_cell_clicked(self, index: int) -> None:
        try:
            if not self._state.can_play():
                return
            if self._state.turn != self._human:
                return

            error = self._state.apply_move(self._human, index)
            if error is not None:
                QMessageBox.information(self, "Tic Tac Toe", error)
                return

            self._render()
            self._maybe_ai_move()
        except Exception:
            self._logger.exception("Error handling CPU cell click")
            QMessageBox.critical(self, "Tic Tac Toe", "Unexpected error. See logs for details.")

    def _maybe_ai_move(self) -> None:
        try:
            if not self._state.can_play():
                return
            if self._state.turn != self._ai:
                return

            level_data = self._level.currentData()
            level = int(level_data) if isinstance(level_data, int) else (self._level.currentIndex() + 1)
            move = pick_move_for_level(self._state, self._ai, level)

            if move is None:
                return

            self._state.apply_move(self._ai, move)
            self._render()
        except Exception:
            self._logger.exception("CPU move failed")
            QMessageBox.critical(self, "Tic Tac Toe", "CPU move failed. See logs for details.")

    def _render(self) -> None:
        try:
            board = [c for c in self._state.board]
            self._board_widget.set_board(board)

            clickable = [False] * 9
            if self._state.can_play() and self._state.turn == self._human:
                for i, c in enumerate(board):
                    clickable[i] = c == ""
            self._board_widget.set_clickable(clickable)

            if self._state.winner is not None:
                if self._state.winner == self._human:
                    self._status.setText(self._status_html("You win", subtitle="Press Reset to play again."))
                else:
                    self._status.setText(self._status_html("CPU wins", subtitle="Press Reset to play again."))
            elif self._state.draw:
                self._status.setText(self._status_html("Draw", subtitle="Press Reset to play again."))
            else:
                if self._state.turn == self._human:
                    self._status.setText(self._status_html("Your move", subtitle=self._meta_line()))
                else:
                    self._status.setText(self._status_html("CPU's move", subtitle=self._meta_line()))
        except Exception:
            self._logger.exception("Render failed")

    def _meta_line(self) -> str:
        level_data = self._level.currentData()
        level = int(level_data) if isinstance(level_data, int) else (self._level.currentIndex() + 1)
        return f'You: <span style="color:#60a5fa;font-weight:700">X</span> &nbsp;•&nbsp; CPU: <span style="color:#f59e0b;font-weight:700">O</span> &nbsp;•&nbsp; CPU Level: <span style="font-weight:700">{level}</span>'

    def _status_html(self, title: str, subtitle: str) -> str:
        return (
            f'<div style="font-size:14pt;font-weight:800;color:#e5e7eb">{title}</div>'
            f'<div style="margin-top:4px;color:#cbd5e1">{subtitle}</div>'
        )
