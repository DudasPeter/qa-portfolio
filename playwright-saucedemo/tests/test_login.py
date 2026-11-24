import pytest
from playwright.sync_api import expect
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage




def test_login_button_is_visible(page):
    login_page = LoginPage(page)
    login_page.open()

    expect(login_page.login_button).to_be_visible()

def test_valid_login(page):
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)
    
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    expect(page).to_have_url(inventory_page.URL)

@pytest.mark.parametrize(
        "username,password,expected_error",
        [
            ("locked_out_user","secret_sauce", "been locked out"),
            ("standard_user","wrong_password", "Username and password do not match"),
            ("wrong_username","secret_sauce", "Username and password do not match"),
            ("","", "Username is required"),
            ("","secret_sauce", "Username is required"),
            ("standard_user","", "Password is required"),
        ],
        ids=["locked_user","wrong_password","wrong_username","empty_fields","empty_username","empty_password"]

)
def test_invalid_login(page, username, password, expected_error):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login(username,password)

    expect(page).to_have_url(login_page.URL)
    expect(login_page.error).to_contain_text(expected_error)