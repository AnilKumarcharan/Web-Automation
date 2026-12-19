
import pytest
from playwright.sync_api import expect

#VALID LOGIN TESTS
@pytest.mark.parametrize("username,password",
    [("standard_user", "secret_sauce"),("problem_user", "secret_sauce")])

def test_valid_login(loginpage,username,password):
    loginpage.open()
    loginpage.login(username,password)
    expect(loginpage.page.locator(".title")).to_have_text("Products")

# INVALID LOGIN TESTS
@pytest.mark.parametrize(
    "username,password,expected",
    [
        (
            "wrong_user",
            "wrong_password",
            "Username and password do not match any user in this service"
        ),
        (
            "",
            "secret_sauce",
            "Username is required"
        ),
        (
            "standard_user",
            "",
            "Password is required"
        )
    ])   

def test_invalid_login(loginpage,username,password,expected):
    loginpage.open()
    loginpage.login(username,password)
    expect(loginpage.ERROR_MESSAGE).to_contain_text(expected)

    
