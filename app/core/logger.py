import logging
import os

# Read log level from environment (default: INFO)
LOG_LEVEL = os.getenv("LOG_LEVEL").upper()

# Validate log level
VALID_LEVELS = {"DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"}
if LOG_LEVEL not in VALID_LEVELS:
    LOG_LEVEL = "INFO"


def get_logger(name: str) -> logging.Logger:
    logger = logging.getLogger(name)

    # Prevent adding multiple handlers
    if not logger.handlers:
        logger.setLevel(LOG_LEVEL)

        # Common formatter
        formatter = logging.Formatter(
            "[%(asctime)s] [%(levelname)s] [%(name)s] - %(message)s"
        )

        # Console handler
        console_handler = logging.StreamHandler()
        console_handler.setFormatter(formatter)
        logger.addHandler(console_handler)

        # File handler (logs saved to file)
        log_file = os.getenv("LOG_FILE")
        file_handler = logging.FileHandler(log_file)
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

        # Prevent logs from being duplicated by root logger
        logger.propagate = False

    return logger