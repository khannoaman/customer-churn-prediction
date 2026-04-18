import sys
from src.utils.logger import get_logger
import traceback

logger = get_logger(__name__)


def error_message_detail(error, error_detail: sys):
    """
    Extract detailed error information including file, line number, and traceback.

    Args:
        error: Exception object
        error_detail (sys): sys module for extracting exception info

    Returns:
        str: formatted error message with full debugging details
    """

    _, _, exc_tb = error_detail.exc_info()

    if exc_tb is None:
        return str(error)

    file_name = exc_tb.tb_frame.f_code.co_filename
    line_number = exc_tb.tb_lineno

    # 🔥 Full traceback (most powerful part)
    traceback_str = traceback.format_exc()

    return (
        f"\nError occurred in python script [{file_name}]"
        f"\nLine number [{line_number}]"
        f"\nError message [{str(error)}]"
        f"\nTraceback:\n{traceback_str}"
    )


class CustomException(Exception):
    """
    Custom exception class for ML pipeline debugging.
    Provides file-level, line-level, and full traceback details.
    """

    def __init__(self, error_message, error_detail: sys):
        super().__init__(error_message)

        self.error_message = error_message_detail(
            error_message,
            error_detail=error_detail
        )

        # log automatically
        logger.error(self.error_message)

    def __str__(self):
        return self.error_message
    


if __name__ == "__main__":
    # Example usage
    try:
        raise ValueError("This is a test error for demonstration.")
    except Exception as e:
        custom_exc = CustomException(e, sys)
