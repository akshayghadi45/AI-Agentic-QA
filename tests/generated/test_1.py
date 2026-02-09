from playwright.sync_api import expect


def test_1(page):
    """Test 1: Forgot Password Link"""

    page.goto(BASE_URL)  # TODO: define URL
    expect(page.locator("TODO_LOCATOR")).to_be_visible()