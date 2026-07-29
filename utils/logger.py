import logging
from pathlib import Path

from utils.artifact_manager import get_log_file

_framework_logger = None

def get_logger(name=None):
    global _framework_logger

    if _framework_logger is None:
        logger = logging.getLogger("Framework")

        if not logger.handlers:
            logger.setLevel(logging.INFO)
            logger.propagate = False

            formatter = logging.Formatter(
                "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
            )

            handler = logging.StreamHandler()
            handler.setFormatter(formatter)

            # File

            log_dir = Path("artifacts/logs")
            log_dir.mkdir(
                parents=True,
                exist_ok=True
            )

            file_handler = logging.FileHandler(
                get_log_file(),
                mode="w"
            )

            file_handler.setFormatter(formatter)

            logger.addHandler(handler)
            logger.addHandler(file_handler)
            _framework_logger = logger

    if name:
        return _framework_logger.getChild(name)

    return _framework_logger