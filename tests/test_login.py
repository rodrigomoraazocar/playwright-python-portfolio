from playwright.sync_api import Page, expect


def test_login_com_sucesso(page: Page):
    # Acessa o site oficial do SauceDemo
    page.goto("https://saucedemo.com/")

    page.locator("#user-name").fill("standard_user")
    page.locator("#password").fill("secret_sauce")
    page.locator("#login-button").click()

    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
