"""BDD steps for login scenario."""

# pylint: disable=not-callable

from behave import given, when, then
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


@given('I open the Swag Labs login page')
def open_login_page(context):
    context.login_page = LoginPage(context.driver)
    context.login_page.open()


@when('I enter username "{user}" and password "{pwd}"')
def enter_credentials(context, user, pwd):
    context.login_page.enter_credentials(user, pwd)


@when('I click the login button')
def click_login(context):
    context.login_page.click_login()


@then('I should be redirected to the inventory page')
def verify_redirect(context):
    inventory_page = InventoryPage(context.driver)
    assert inventory_page.is_opened()
