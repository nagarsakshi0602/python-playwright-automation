import json

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.json_reader import JsonReader
from utils.test_data_reader import TestDataReader


def test_valid_login(page):
        login_page = LoginPage(page)
        login_page.navigate("https://www.saucedemo.com")

        credentials = TestDataReader.get_valid_user()

        login_page.login(
            credentials["username"],
            credentials["password"]
        )

        inventory_page = InventoryPage(page)

        assert inventory_page.is_inventory_page_loaded()