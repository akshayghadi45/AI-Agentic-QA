from playwright.sync_api import expect


def test_3(page):
    """Test 3: Password Reset"""

    page.click("TODO_SELECTOR")
    page.fill("TODO_INPUT", "TODO_VALUE")
    expect(page.locator("TODO_LOCATOR")).to_be_visible()