from playwright.sync_api import Page, expect


def test_titulo_do_playwright(page: Page):
    # Acessa o site oficial do Playwright
    page.goto("https://playwright.dev/")

    # Verifica se o título da página é o esperado (texto original do site, em inglês)
    expect(page).to_have_title(
        "Fast and reliable end-to-end testing for modern web apps | Playwright")
