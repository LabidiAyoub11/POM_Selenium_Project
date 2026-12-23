import pytest
from selenium import webdriver

from PAGES.Login_Page.LoginPage import LoginPage

"""
@pytest.fixture(params=["chrome", "edge"])
def driver(request):

    browser_name = request.param

    if browser_name == "chrome":
        browser = webdriver.Chrome()

    elif browser_name == "edge":
        browser = webdriver.Edge()

    else:
        raise ValueError(f"Unsupported browser: {browser_name}")

    browser.maximize_window()

    yield browser

    browser.quit()
    
    
"""


@pytest.fixture
def driver(request):

    driver = webdriver.Chrome()

    try:


         driver.maximize_window()
         yield driver

    finally:

        driver.quit()






