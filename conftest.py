import pytest
from fixtures.browser_fixture import page

@pytest.fixture
def sample_data():
    return {"username" : "admin", "password" : "admin123"}