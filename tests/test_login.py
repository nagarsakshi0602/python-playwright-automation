import json

import pytest

from constants.error_messages import ErrorMessages
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.json_reader import JsonReader
from utils.data_reader import DataReader

reader = DataReader("test_data/login_data.json")

@pytest.mark.smoke
@pytest.mark.ui
def test_valid_login(page, config):
        login_page = LoginPage(page)
        login_page.navigate(config.get_base_url())

        user = reader.get_data("valid_user")

        login_page.login(
            user["username"],
            user["password"]
        )

        inventory_page = InventoryPage(page)

        assert inventory_page.is_inventory_page_loaded()

@pytest.mark.regression
@pytest.mark.ui
def test_locked_user(page, config):
    login_page = LoginPage(page)
    login_page.navigate(config.get_base_url())

    user = reader.get_data("locked_user")

    login_page.login(
        user["username"],
        user["password"]
    )
    actual_error = login_page.get_error_message()

    assert  actual_error ==  ErrorMessages.LOCKED_USER, (f"Expected '{ErrorMessages.LOCKED_USER}' "f"but got '{actual_error}'"
)

@pytest.mark.regression
@pytest.mark.ui
def test_invalid_username(page, config):
    login_page = LoginPage(page)
    login_page.navigate(config.get_base_url())

    user = reader.get_data("invalid_username")

    login_page.login(
        user["username"],
        user["password"]
    )
    actual_error = login_page.get_error_message()
    assert  actual_error ==  ErrorMessages.INVALID_CREDENTIALS, (f"Expected '{ErrorMessages.INVALID_CREDENTIALS}' "f"but got '{actual_error}'"
)

@pytest.mark.regression
@pytest.mark.ui
def test_invalid_password(page, config):
    login_page = LoginPage(page)
    login_page.navigate(config.get_base_url())

    user = reader.get_data("invalid_password")

    login_page.login(
        user["username"],
        user["password"]
    )
    actual_error = login_page.get_error_message()
    assert  actual_error ==  ErrorMessages.INVALID_CREDENTIALS, (f"Expected '{ErrorMessages.INVALID_CREDENTIALS}' "f"but got '{actual_error}'"
)