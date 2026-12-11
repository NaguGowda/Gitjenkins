import pytest
from playwright.sync_api import Page

@pytest.mark.sanity
def test_wall(page: Page):
    page.goto("https://www.google.com")
    page.wait_for_timeout(5000)

    page.close()