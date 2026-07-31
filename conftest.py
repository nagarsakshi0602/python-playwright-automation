import pytest
from utils.config_reader import ConfigReader
from fixtures.config_fixture import config
from fixtures.browser_fixture import browser
from fixtures.context_fixture import context
from fixtures.page_fixture import page
from fixtures.api_fixture import api_request_context
from fixtures.api_fixture import api_base_url
from fixtures.api_fixture import api_auth_headers
from fixtures.api_fixture import api_auth_client

def pytest_addoption(parser):
    parser.addoption(
        "--env",
        action="store",
        default="qa",
        help="Environment to run tests against"
    )

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield

    report = outcome.get_result()

    setattr(
        item,
        f"rep_{report.when}",
        report
    )