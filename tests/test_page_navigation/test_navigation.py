from PAGES.Login_Page.LoginPage import LoginPage


def test_navigation(login_page):


    # 3. Login and navigate to SecurePage
    my_secure_page = login_page.login(
        "tomsmith",
        "SuperSecretPassword!"
    )

    # 4. Verify successful navigation
    assert "/secure" in login_page.driver.current_url

    # 5. Verify successful login message
    assert "You logged into a secure area!" in (
        my_secure_page.get_success_message()
    )

    # 6. Logout and navigate back to LoginPage
    login_page = my_secure_page.click_logout()

    # 7. Verify logout URL
    assert "/login" in login_page.driver.current_url

    # 8. Verify logout message
    assert "You logged out of the secure area!" in login_page.get_logout_message()

    # 9. Verify login page is displayed
    assert login_page.find_element(
        login_page.username_locator
    ).is_displayed()