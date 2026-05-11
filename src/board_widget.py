from __future__ import annotations

from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtWidgets import QGridLayout, QPushButton, QWidget


class BoardWidget(QWidget):
    cell_clicked = pyqtSignal(int)

    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self._cells: list[QPushButton] = []
        self._board: list[str] = [""] * 9
        self._clickable: list[bool] = [False] * 9

        grid = QGridLayout()
        grid.setSpacing(6)
        for i in range(9):
            btn = QPushButton("")
            btn.setFixedSize(90, 90)
            btn.setObjectName("tttCell")
            btn.clicked.connect(lambda _=False, idx=i: self.cell_clicked.emit(idx))
            self._cells.append(btn)
            grid.addWidget(btn, i // 3, i % 3)

        self.setLayout(grid)
        self.render()

    def set_board(self, board: list[str]) -> None:
        self._board = (board + [""] * 9)[:9]
        self.render()

    def set_clickable(self, clickable: list[bool]) -> None:
        self._clickable = (clickable + [False] * 9)[:9]
        self.render()

    def render(self) -> None:
        for i, btn in enumerate(self._cells):
            mark = self._board[i]
            btn.setText(mark)
            btn.setProperty("mark", mark)
            btn.setEnabled(bool(self._clickable[i]))
            btn.setFocusPolicy(Qt.FocusPolicy.NoFocus)
            btn.style().unpolish(btn)
            btn.style().polish(btn)
