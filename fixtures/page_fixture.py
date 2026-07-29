from datetime import datetime

import pytest
from pathlib import Path

from utils.artifact_manager import get_screenshot_path
from utils.logger import get_logger

logger = get_logger("PageFixture")
@pytest.fixture
def page(context, request):
    logger.info("Creating page")
    page = context.new_page()

    yield page

    if (
        hasattr(request.node, "rep_call")
        and request.node.rep_call.failed
    ):

        screenshot_dir = get_screenshot_path(request.node.name)

        page.screenshot(
            path=str(screenshot_dir)
        )

        logger.info(f"Screenshot captured for {request.node.name}")

    logger.info("Closing page")


    page.close()