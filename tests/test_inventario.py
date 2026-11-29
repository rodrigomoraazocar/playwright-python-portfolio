from playwright.sync_api import Page, expect


def test_inventario(page: Page):

    page.goto("https://www.saucedemo.com/inventory.html")
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
    expect(page.locator(".inventory_item")).to_have_count(6)
