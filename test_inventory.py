
from playwright.sync_api import expect

def test_inventory_products(logged_in_inventorypage):
    products = logged_in_inventorypage.PRODUCTS
    expect(products).to_have_count(6)

def test_add_product_to_cart(logged_in_inventorypage):
    logged_in_inventorypage.add_backpack_to_cart()
    expect(logged_in_inventorypage.CART_BADGE).to_have_text("1")

def test_logout(logged_in_inventorypage,page):
    logged_in_inventorypage.logout()
    expect(page.locator("#login-button")).to_be_visible()


