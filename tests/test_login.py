from playwright.sync_api import Browser, expect


def test_login_com_sucesso(browser: Browser):
    context = browser.new_context(storage_state=None)
    page = context.new_page()

    page.goto("https://www.saucedemo.com/")
    page.locator("#user-name").fill("standard_user")
    page.locator("#password").fill("secret_sauce")
    page.locator("#login-button").click()

    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
    context.close()
