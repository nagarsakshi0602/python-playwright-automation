import pytest
from utils.config_reader import ConfigReader
from fixtures.config_fixture import config
from fixtures.browser_fixture import page

def pytest_addoption(parser):
    parser.addoption(
        "--env",
        action="store",
        default="qa",
        help="Environment to run tests against"
    )