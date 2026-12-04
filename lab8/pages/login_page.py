"""Page Object for the login page."""

from selenium.webdriver.common.by import By


class LoginPage:
    """Swag Labs login page."""

    def __init__(self, driver):
        self.driver = driver

    def open(self):
        """Open login page."""
        self.driver.get("https://www.saucedemo.com/")

    def enter_credentials(self, username, password):
        """Enter username and password."""
        self.driver.find_element(
            By.ID, "user-name"
        ).send_keys(username)

        self.driver.find_element(
            By.ID, "password"
        ).send_keys(password)

    def click_login(self):
        """Click login button."""
        self.driver.find_element(
            By.ID, "login-button"
        ).click()
