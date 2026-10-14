from playwright.sync_api import expect
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

def test_login_button_is_visible(page):
    login_page = LoginPage(page)
    login_page.open()

    expect(login_page.login_button).to_be_visible()

def test_standard_user_login_with_valid_credentials(page):
    login_page = LoginPage(page)
    inventory = InventoryPage(page)
    login_page.open()

    login_page.login("standard_user", "secret_sauce")

    expect(page).to_have_url(InventoryPage.URL)
    expect(inventory.title).to_have_text("Products")

def test_locked_out_user_cannot_login(page):
    login_page = LoginPage(page)
    login_page.open()

    login_page.login("locked_out_user", "secret_sauce")

    expect(login_page.error).to_contain_text("locked out")

def test_login_with_wrong_password(page):
    login_page = LoginPage(page)
    login_page.open()

    login_page.login("standard_user", "wrong_password")

    expect(login_page.error).to_contain_text("Username and password do not match")

def test_login_with_wrong_username(page):
    login_page = LoginPage(page)
    login_page.open()

    login_page.login("wrong_username", "secret_sauce")

    expect(login_page.error).to_contain_text("Username and password do not match")

def test_login_with_empty_username(page):
    login_page = LoginPage(page)
    login_page.open()

    login_page.login("", "secret_sauce")

    expect(login_page.error).to_contain_text("Username is required")

def test_login_with_empty_password(page):
    login_page = LoginPage(page)
    login_page.open()

    login_page.login("standard_user", "")

    expect(login_page.error).to_contain_text("Password is required")