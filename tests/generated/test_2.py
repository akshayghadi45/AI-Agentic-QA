from playwright.sync_api import expect


def test_2(page):
    """Test 2: Password Reset Email"""

    page.fill("TODO_INPUT", "TODO_VALUE")
    expect(page.locator("TODO_LOCATOR")).to_be_visible()