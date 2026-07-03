"""
Logging configuration for the trading bot.

Sets up a FileHandler that writes structured log entries to logs/trading_bot.log.
Logs outgoing API request payloads, raw API responses, and exceptions with full
stack traces. Avoids noisy debug-level logs for routine internal calls.
"""

import logging
import os

LOG_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "logs")
LOG_FILE = os.path.join(LOG_DIR, "trading_bot.log")

LOG_FORMAT = "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
DATE_FORMAT = "%Y-%m-%d %H:%M:%S"


def setup_logging() -> None:
    """
    Configure file-based logging for the trading bot.

    - Creates the logs/ directory if it does not exist.
    - Attaches a FileHandler (INFO level) to the 'bot' logger hierarchy.
    - Attaches a StreamHandler (WARNING level) so only errors/warnings print
      to the console — keeps normal CLI output clean.
    - Sets third-party library loggers (urllib3, binance internals) to WARNING
      to suppress noisy debug output.
    """
    # Ensure log directory exists
    os.makedirs(LOG_DIR, exist_ok=True)

    formatter = logging.Formatter(LOG_FORMAT, datefmt=DATE_FORMAT)

    # --- File handler: captures everything INFO and above ---
    file_handler = logging.FileHandler(LOG_FILE, encoding="utf-8")
    file_handler.setLevel(logging.INFO)
    file_handler.setFormatter(formatter)

    # --- Console handler: only WARNING+ so CLI output stays clean ---
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.WARNING)
    console_handler.setFormatter(formatter)

    # Configure the root 'bot' logger
    bot_logger = logging.getLogger("bot")
    bot_logger.setLevel(logging.INFO)

    # Avoid duplicate handlers if setup_logging is called more than once
    if not bot_logger.handlers:
        bot_logger.addHandler(file_handler)
        bot_logger.addHandler(console_handler)

    # Suppress noisy third-party loggers
    for noisy_logger in ("urllib3", "binance", "requests"):
        logging.getLogger(noisy_logger).setLevel(logging.WARNING)
