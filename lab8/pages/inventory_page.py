"""Page Object for the inventory page."""

from selenium.webdriver.common.by import By

class InventoryPage:
    """Swag Labs inventory page."""

    def __init__(self, driver):
        self.driver = driver

    def is_opened(self):
        """Check that inventory page is opened."""
        return (
            "inventory.html" in self.driver.current_url
            and self.driver.find_element(
                By.CLASS_NAME, "title"
            ).text == "Products"
        )