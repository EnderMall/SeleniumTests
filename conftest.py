import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


def pytest_addoption(parser):
    parser.addoption(
        "--language",
        action="store",
        default="en",
        help="Choose browser language: en, ru, fr, es, etc.",
    )
    parser.addoption(
        "--headless",
        action="store_true",
        default=False,
        help="Run Chrome in headless mode",
    )


@pytest.fixture(scope="function")
def browser(request):
    user_language = request.config.getoption("language")

    options = Options()
    options.add_experimental_option("prefs", {"intl.accept_languages": user_language})
    options.add_argument("--window-size=1920,1080")

    if request.config.getoption("headless"):
        options.add_argument("--headless=new")

    print(f"\nstart chrome browser for test with language: {user_language}...")
    browser = webdriver.Chrome(options=options)

    yield browser

    print("\nquit browser...")
    browser.quit()
