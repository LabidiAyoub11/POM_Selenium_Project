import pytest
from PAGES.Login_Page.LoginPage import LoginPage


@pytest.fixture
def login_page(driver):

    page = LoginPage(driver)

    page.open_login_page()

    return page