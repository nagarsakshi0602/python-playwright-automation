import pytest
from pathlib import Path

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

        screenshot_dir = Path(
            "artifacts/screenshots"
        )

        screenshot_dir.mkdir(
            parents=True,
            exist_ok=True
        )

        page.screenshot(
            path=screenshot_dir /
            f"{request.node.name}.png"
        )
        logger.info(f"Screenshot captured for {request.node.name}")
        logger.info("Closing page")


    page.close()