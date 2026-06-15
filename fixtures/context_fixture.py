import pytest

from utils.logger import get_logger

logger = get_logger("ContextFixture")
@pytest.fixture
def context(browser, request):
    logger.info(
        "Creating browser context"
    )
    context = browser.new_context()

    logger.info(
        "Starting playwright trace"
    )
    context.tracing.start(
        screenshots=True,
        snapshots=True,
        sources=True
    )

    yield context

    logger.info(
        "Stopping Playwright trace"
    )
    context.tracing.stop(
        path=f"artifacts/traces/{request.node.name}.zip"
    )
    logger.info(
        "Closing browser context"
    )
    context.close()