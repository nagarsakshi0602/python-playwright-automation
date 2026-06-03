from playwright.sync_api import sync_playwright


def test_addition():
    assert 2+2 == 4

def test_user(sample_data):
    assert sample_data["username"] == "admin"

def test_google_title():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto("https://www.google.com")

        assert "Google" in page.title()

        browser.close()