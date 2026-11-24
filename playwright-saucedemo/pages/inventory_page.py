from playwright.sync_api import Page

class InventoryPage:
    URL = "https://www.saucedemo.com/inventory.html"

    def __init__(self, page: Page):
        self.page = page
        self.title = page.locator("[data-test=\"title\"]")
        self.burger_menu_button = page.get_by_role("button", name="Open Menu")
        self.logout_button = page.locator("[data-test=\"logout-sidebar-link\"]")


    def logout(self):
        self.burger_menu_button.click()
        self.logout_button.click()
