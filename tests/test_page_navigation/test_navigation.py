from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_navigation(login_page):

    wait = WebDriverWait(login_page.driver, 10)

    # 3. Login and navigate to SecurePage
    my_secure_page = login_page.login(
        "tomsmith",
        "SuperSecretPassword!"
    )

    wait.until(
        EC.url_contains("/secure")
    )

    # 4. Verify successful navigation
    assert "/secure" in login_page.driver.current_url

    # 5. Verify successful login message
    assert "You logged into a secure area!" in (
        my_secure_page.get_success_message()
    )

    # 6. Logout and navigate back to LoginPage
    login_page = my_secure_page.click_logout()

    wait.until(
        EC.url_contains("/login")
    )

    # 7. Verify logout URL
    assert "/login" in login_page.driver.current_url

    # 8. Verify logout message
    assert "You logged out of the secure area!" in login_page.get_logout_message()

    # 9. Verify login page is displayed
    assert login_page.find_element(
        login_page.username_locator
    ).is_displayed()

    #pytest tests/test_page_navigation/test_navigation.py -v to run current test file

    #pytest tests/test_page_navigation/test_navigation.py -n 2 -v to run 2 parllel tests on both browsers

    #pytest tests/test_page_navigation/test_navigation.py -n 4 -v to run 4 parllel tests

    # pytest tests/test_page_navigation/test_navigation.py -n auto -v to run automatically counted parllel tests


    #pytest tests/ -n auto -v to run all tests in parallel

    # pytest tests/ -n 2 -v to run 2 tests in parallel ( if tests = 6, all tests will run but 2 at a time )

    #pytest tests/test_navigation.py::test_navigation tests/test_login_page.py::test_login_page -n 2 -v to run specific tests