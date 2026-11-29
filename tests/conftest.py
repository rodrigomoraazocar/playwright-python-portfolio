from pathlib import Path

import pytest
from playwright.sync_api import Browser

AUTH_FILE = Path(".auth/state.json")


@pytest.fixture(scope="session", autouse=True)
def login_state(browser: Browser):
    AUTH_FILE.parent.mkdir(exist_ok=True)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://www.saucedemo.com/")
    page.locator("#user-name").fill("standard_user")
    page.locator("#password").fill("secret_sauce")
    page.locator("#login-button").click()
    page.wait_for_url("**/inventory.html")
    context.storage_state(path=AUTH_FILE)
    context.close()


@pytest.fixture
def browser_context_args(browser_context_args, login_state):
    return {**browser_context_args, "storage_state": str(AUTH_FILE)}
