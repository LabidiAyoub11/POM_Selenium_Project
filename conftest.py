import pytest
from selenium import webdriver

@pytest.fixture
def driver():

    driver = webdriver.Chrome()

    driver.fullscreen_window()

    try:

        yield driver


    finally:

        driver.quit()