from __future__ import annotations

import logging
import os
import sys
import traceback
from logging.handlers import RotatingFileHandler
from pathlib import Path
from typing import Final

from PyQt6.QtCore import qInstallMessageHandler


DEFAULT_LOG_DIR: Final[str] = "logs"
DEFAULT_LOG_FILE: Final[str] = "app.log"


def configure_logging(log_dir: str = DEFAULT_LOG_DIR, filename: str = DEFAULT_LOG_FILE) -> Path:
    """
    Configure Python logging with:
    - Console handler (INFO)
    - Rotating file handler (DEBUG), 1MB x 5 backups
    """
    root = logging.getLogger()
    if root.handlers:
        # Avoid duplicate handlers when re-running in dev.
        return _log_path(log_dir, filename)

    level_name = os.environ.get("GLUON_LOG_LEVEL", "INFO").upper().strip()
    level = getattr(logging, level_name, logging.INFO)
    root.setLevel(logging.DEBUG)

    log_path = _log_path(log_dir, filename)
    log_path.parent.mkdir(parents=True, exist_ok=True)

    fmt = logging.Formatter(
        fmt="%(asctime)s.%(msecs)03d %(levelname)s %(name)s [%(process)d:%(threadName)s] %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    console = logging.StreamHandler(stream=sys.stderr)
    console.setLevel(level)
    console.setFormatter(fmt)

    file_handler = RotatingFileHandler(
        log_path,
        maxBytes=1_000_000,
        backupCount=5,
        encoding="utf-8",
    )
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(fmt)

    root.addHandler(console)
    root.addHandler(file_handler)

    logging.getLogger(__name__).info("Logging initialized (level=%s, file=%s)", level_name, log_path)
    return log_path


def install_exception_hooks() -> None:
    """
    Install hooks to log uncaught exceptions and Qt messages.
    """
    logger = logging.getLogger(__name__)

    def excepthook(exc_type, exc, tb) -> None:  # type: ignore[no-untyped-def]
        try:
            logger.critical("Uncaught exception", exc_info=(exc_type, exc, tb))
        finally:
            # Keep default behavior (prints to stderr) for dev visibility.
            sys.__excepthook__(exc_type, exc, tb)

    sys.excepthook = excepthook

    def qt_message_handler(mode, context, message) -> None:  # type: ignore[no-untyped-def]
        # Map Qt message modes to python logging levels.
        # Qt types are enums; compare by name to avoid import/version differences.
        try:
            mode_name = getattr(mode, "name", str(mode))
        except Exception:
            mode_name = str(mode)

        qt_logger = logging.getLogger("qt")
        prefix = ""
        if context is not None:
            file = getattr(context, "file", None) or ""
            line = getattr(context, "line", None)
            function = getattr(context, "function", None) or ""
            if file:
                prefix = f"{file}:{line or 0} {function} - "

        if "Debug" in mode_name:
            qt_logger.debug("%s%s", prefix, message)
        elif "Info" in mode_name:
            qt_logger.info("%s%s", prefix, message)
        elif "Warning" in mode_name:
            qt_logger.warning("%s%s", prefix, message)
        elif "Critical" in mode_name:
            qt_logger.error("%s%s", prefix, message)
        elif "Fatal" in mode_name:
            qt_logger.critical("%s%s", prefix, message)
        else:
            qt_logger.info("%s%s", prefix, message)

    try:
        qInstallMessageHandler(qt_message_handler)
        logger.debug("Installed Qt message handler")
    except Exception:
        logger.exception("Failed installing Qt message handler")


def format_exception_short() -> str:
    exc_type, exc, tb = sys.exc_info()
    if exc_type is None:
        return ""
    return "".join(traceback.format_exception(exc_type, exc, tb))


def _log_path(log_dir: str, filename: str) -> Path:
    return Path(log_dir) / filename

