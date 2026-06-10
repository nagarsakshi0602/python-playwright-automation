import pytest
from utils.config_reader import ConfigReader



@pytest.fixture(scope="session")
def config(request):
    env = request.config.getoption("--env")

    return ConfigReader(env)