from __future__ import annotations

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QMainWindow

from src.cpu_panel import CpuPanel


class TicTacToeWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("Tic Tac Toe")
        # Fixed portrait window (9:16 aspect ratio).
        self.setWindowFlags(self.windowFlags() & ~Qt.WindowType.WindowMaximizeButtonHint)
        self.setFixedSize(360, 640)

        self._cpu = CpuPanel()
        self.setCentralWidget(self._cpu)
