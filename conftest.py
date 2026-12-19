
import pytest

from login_page import LoginPage
from inventory_page import InventoryPage

@pytest.fixture
def loginpage(page):
    return LoginPage(page)

@pytest.fixture
def inventorypage(page):
    return InventoryPage(page)

@pytest.fixture
def logged_in_inventorypage(loginpage,inventorypage):
    loginpage.open()
    loginpage.login("standard_user","secret_sauce")
    return inventorypage

