from playwright.sync_api import sync_playwright, expect

def test_saucedemo_login_page_loads():

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless = False)
        page = browser.new_page()
        page.goto("https://www.saucedemo.com/")
        heading = page.locator(".login_logo")
        expect(heading).to_have_text("Swag Labs")
        browser.close()