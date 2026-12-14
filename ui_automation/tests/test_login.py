# from playwright.sync_api import expect
# from ui_automation.pages import login_page
# from ui_automation.pages.login_page import LoginPage
# from ui_automation.utilities.config import (VALID_USERNAME, VALID_PASSWORD, INVALID_USERNAME, INVALID_PASSWORD, LOCKED_USERNAME)

# def test_valid_Login(page):

#     Login_page  = LoginPage(page)
#     Login_page.open()
#     Login_page.login(VALID_USERNAME, VALID_PASSWORD)   
#     expect(page).to_have_url("https://www.saucedemo.com/inventory.html")

# def test_invalid_login(page):
#     login_page  = LoginPage(page)
#     login_page.open()
#     login_page.login(INVALID_USERNAME, INVALID_PASSWORD)    
#     expect(login_page.error_message).to_be_visible()
#     expect(login_page.error_message).to_contain_text("Username and password do not match")

# def test_locked_out_user_login(page):
#     login_page = LoginPage(page)
#     login_page.open()
#     login_page.login(LOCKED_USERNAME, VALID_PASSWORD)
#     expect(login_page.error_message).to_be_visible()
#     expect(login_page.error_message).to_contain_text("Sorry, this user has been locked out.")
import pytest
from playwright.sync_api import expect
from ui_automation.pages.login_page import LoginPage
from ui_automation.utilities.config import (BASE_URL, VALID_USERNAME, VALID_PASSWORD, INVALID_USERNAME, INVALID_PASSWORD, LOCKED_USERNAME)

def test_valid_login(page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login(VALID_USERNAME, VALID_PASSWORD)
    expect(page).to_have_url(BASE_URL + "inventory.html")

@pytest.mark.parametrize("username, password, expected_error", [
    (INVALID_USERNAME, VALID_PASSWORD, "Username and password do not match"),
    (VALID_USERNAME, INVALID_PASSWORD, "Username and password do not match"),
    (LOCKED_USERNAME, VALID_PASSWORD, "Sorry, this user has been locked out."),
    ("",VALID_PASSWORD, "Username is required"),
    (VALID_USERNAME,"", "Password is required"),    
],
ids =["invalid_username", "invalid_password", "locked_out_user", "empty_username", "empty_password"]
)

def test_invalid_login(page, username, password, expected_error):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login(username, password)
    expect(login_page.error_message).to_be_visible()
    expect(login_page.error_message).to_contain_text(expected_error)

    expect(page).to_have_url(BASE_URL)