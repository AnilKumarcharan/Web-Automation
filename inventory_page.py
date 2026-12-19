
from playwright.sync_api import Page

class InventoryPage:
    def __init__(self,page:Page):
        self.page = page
#locators:   
        self.TITLE = page.locator(".title")
        self.PRODUCTS = page.locator(".inventory_item")
        self.ADD_BACKPACK = page.locator(
            "[data-test='add-to-cart-sauce-labs-backpack']")
        self.CART_BADGE = page.locator(".shopping_cart_badge")
        self.MENU_BUTTON = page.locator("#react-burger-menu-btn")
        self.LOGOUT_LINK = page.locator("#logout_sidebar_link")

    def add_backpack_to_cart(self):
        self.ADD_BACKPACK.click()

    def logout(self):
        self.MENU_BUTTON.click()
        self.LOGOUT_LINK.click()



          

       


