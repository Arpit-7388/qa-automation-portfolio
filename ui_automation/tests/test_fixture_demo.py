from playwright.sync_api import expect

def test_page_title(page):
    page.goto("https://www.saucedemo.com")
    expect(page).to_have_title("Swag Labs") 

def test_login_button_visible(page):
    page.goto("https://www.saucedemo.com")
    expect(page.locator("#login-button")).to_be_visible()


