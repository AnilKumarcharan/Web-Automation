
from playwright.sync_api import Page

class LoginPage:
    def __init__(self,page):
        self.page = page

        self.USERNAME = page.locator("#user-name")
        self.PASSWORD = page.locator("#password")
        self.LOGIN_BUTTON = page.locator("#login-button")
        self.ERROR_MESSAGE = page.locator("[data-test='error']")

    def open(self):
        self.page.goto("https://www.saucedemo.com/")

    def login(self,username,password):
        self.USERNAME.fill(username)
        self.PASSWORD.fill(password)
        self.LOGIN_BUTTON.click()

    
    



       