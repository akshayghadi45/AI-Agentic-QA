from playwright.sync_api import expect


def test_4(page):
    """Test 4: Password Reset Link Click"""

    page.click("TODO_SELECTOR")
    expect(page.locator("TODO_LOCATOR")).to_be_visible()