from playwright.sync_api import expect
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


def test_logout(page):
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)

    login_page.open()
    login_page.login("standard_user", "secret_sauce")
    
    expect(page).to_have_url(inventory_page.URL)

    inventory_page.logout()

    expect(page).to_have_url(login_page.URL)
    expect(login_page.login_button).to_be_visible()