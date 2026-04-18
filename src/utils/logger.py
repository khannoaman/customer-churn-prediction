import logging
import os
from datetime import datetime
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

def get_logger(name = None):
    """
    Create and return a configured logger instance.

    This function initializes the root logger only once (lazy initialization)
    with both console and file handlers. Subsequent calls reuse the existing
    configuration to avoid duplicate logs.

    Logging behavior:
    - Console logging level is controlled via the `LOG_LEVEL` environment variable
      (default: INFO).
    - File logging always captures DEBUG-level logs for full traceability.
    - Log files are stored in the `logs/` directory with a timestamped filename.

    Args:
        name (str, optional):
            Name of the logger, typically passed as `__name__` from the calling module.
            If None, the root logger is returned.

    Returns:
        logging.Logger:
            Configured logger instance.

    Environment Variables:
        LOG_LEVEL:
            Controls console verbosity (e.g., DEBUG, INFO, WARNING, ERROR).
            Example: LOG_LEVEL=DEBUG

    Example:
        >>> from src.utils.logger import get_logger
        >>> logger = get_logger(__name__)
        >>> logger.info("Pipeline started")
        >>> logger.debug("Debugging details")
    """

    root_logger = logging.getLogger()

    # Setup only once
    if not root_logger.handlers:
        root_logger.setLevel(logging.DEBUG)

        os.makedirs("logs", exist_ok=True)

        log_filename = f"logs/pipeline_{datetime.now().strftime('%Y%m%d')}.log"

        formatter = logging.Formatter(
            fmt="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S"
        )

        log_level = os.getenv("LOG_LEVEL", "INFO").upper()

        console_handler = logging.StreamHandler()
        console_handler.setLevel(getattr(logging, log_level, logging.INFO))
        console_handler.setFormatter(formatter)

        file_handler = logging.FileHandler(log_filename)
        file_handler.setLevel(logging.DEBUG)
        file_handler.setFormatter(formatter)

        root_logger.addHandler(console_handler)
        root_logger.addHandler(file_handler)

    return logging.getLogger(name) if name else root_logger


if __name__ == "__main__":
    # Example usage
    logger = get_logger()
    logger.info("Logger initialized successfully.")