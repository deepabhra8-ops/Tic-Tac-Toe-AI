import sys
import logging
from PyQt6.QtWidgets import QApplication

from src.tictactoe_window import TicTacToeWindow
from src.theme import app_stylesheet
from src.logging_setup import configure_logging, install_exception_hooks

if __name__ == '__main__':
    configure_logging()
    install_exception_hooks()
    logger = logging.getLogger(__name__)

    try:
        app = QApplication(sys.argv)
        app.setStyleSheet(app_stylesheet())
        window = TicTacToeWindow()
        window.show()
        sys.exit(app.exec())
    except Exception:
        logger.exception("Fatal error during app startup/run")
        raise
