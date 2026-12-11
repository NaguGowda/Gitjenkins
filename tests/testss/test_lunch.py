import pytest
# from patchright.sync_api import Playwright
from playwright.sync_api import Page, expect, Playwright


# browser-->context(user profile)-->page

@pytest.mark.sanity
def test_fileupload(playwright: Playwright):
    # chromium = playwright.chromium
    # brower = chromium.launch(headless=False)

    # or
    browser = playwright.chromium.launch(headless=False) #create browser
    context = browser.new_context() #create context

    page1 = context.new_page()
    page1.goto("https://www.google.com")
    expect(page1).to_have_title("Google")

    page2 = context.new_page()
    page2.goto("https://www.facebook.com")
    title = expect(page2).to_have_title("Facebook – log in or sign up")
    print("title of the page is  : ",title)
    page1.wait_for_timeout(7000)
    page2.wait_for_timeout(7000)

    context.close()
    browser.close()


