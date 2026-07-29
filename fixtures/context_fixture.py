import pytest

from utils.artifact_manager import get_trace_path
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
    trace_path = get_trace_path(
        request.node.name
    )

    context.tracing.stop(
        path=str(trace_path)
    )
    logger.info(
        "Closing browser context"
    )
    context.close()