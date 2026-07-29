from datetime import datetime
from pathlib import Path
import os


def get_worker_id():
    return os.environ.get(
        "PYTEST_XDIST_WORKER",
        "master"
    )


def get_date_folder():
    return datetime.now().strftime(
        "%Y%m%d"
    )


def create_directory(path: Path):
    path.mkdir(
        parents=True,
        exist_ok=True
    )
    return path


def get_log_file():

    log_dir = create_directory(
        Path("artifacts/logs")
    )

    worker_id = get_worker_id()

    return log_dir / f"{worker_id}.log"


def get_screenshot_path(test_name):

    screenshot_dir = create_directory(
        Path("artifacts/screenshots")
        / get_date_folder()
    )

    timestamp = datetime.now().strftime(
        "%H%M%S_%f"
    )

    return (
        screenshot_dir
        / f"{test_name}_{timestamp}.png"
    )


def get_trace_path(test_name):

    trace_dir = create_directory(
        Path("artifacts/traces")
        / get_date_folder()
    )

    timestamp = datetime.now().strftime(
        "%H%M%S_%f"
    )

    return (
        trace_dir
        / f"{test_name}_{timestamp}.zip"
    )