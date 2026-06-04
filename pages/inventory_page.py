from pages.base_page import BasePage


class InventoryPage(BasePage):
    INVENTORY_TITLE = ".title"

    def get_inventory_title(self):
        return self.get_text(self.INVENTORY_TITLE)

    def is_inventory_page_loaded(self):
        return self.get_inventory_title() == "Products"