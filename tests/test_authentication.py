import pytest
from utils.logger import logger


@pytest.mark.authentication
@pytest.mark.smoke
@pytest.mark.critical
class TestAuthentication:

    def test_successful_login_with_valid_credentials(self, login_page, config):
        logger.info("TEST: Successful login with valid credentials")
        credentials = config['credentials']['valid_user']
        login_page.navigate_to_login_page()
        login_page.login(credentials['email'], credentials['password'])
        assert login_page.header.is_logged_in(), "User should be logged in"
        assert "shop" in login_page.get_current_url(), "Should be on account page"
        logger.info("User logged in successfully")

    def test_login_failure_with_invalid_password(self, login_page, config):
        logger.info("TEST: Login failure with invalid password")
        valid_email = config['credentials']['valid_user']['email']
        invalid_password = config['credentials']['invalid_user']['password']
        login_page.navigate_to_login_page()
        login_page.login(valid_email, invalid_password)
        assert login_page.is_error_displayed(), "Error message should be displayed"
        assert not login_page.header.is_logged_in(), "User should not be logged in"
        error_message = login_page.get_error_message()
        assert error_message != "", "Error message should not be empty"
        assert "invalid" in error_message.lower() or "error" in error_message.lower(), \
            "Error message should indicate login failure"

        logger.info(f"Login correctly failed with error: {error_message}")

    def test_login_failure_with_invalid_email(self, login_page, config):
        logger.info("TEST: Login failure with invalid email")
        invalid_email = config['credentials']['invalid_user']['email']
        password = config['credentials']['valid_user']['password']
        login_page.navigate_to_login_page()
        login_page.login(invalid_email, password)
        assert login_page.is_error_displayed(), "Error message should be displayed"
        assert not login_page.header.is_logged_in(), "User should not be logged in"
        logger.info("Login correctly failed with invalid email")

    @pytest.mark.parametrize("email,password", [
        ("", "password123"),  # Empty email
        ("test@test.com", ""),  # Empty password
        ("", ""),  # Both empty
    ])
    def test_login_with_empty_credentials(self, login_page, email, password):
        logger.info(f"TEST: Login with empty fields - email: '{email}', password: '{password}'")
        login_page.navigate_to_login_page()
        login_page.login(email, password)
        # Either error message should be shown or login should not succeed
        is_error_shown = login_page.is_error_displayed()
        is_logged_in = login_page.header.is_logged_in()
        assert is_error_shown or not is_logged_in, \
            "Either error should be displayed or login should fail"
        logger.info("Empty field validation working correctly")

    def test_logout_functionality(self, login_page, config):
        logger.info("TEST: Logout functionality")
        login_page.navigate_to_login_page()
        login_page.login_with_valid_credentials()
        assert login_page.header.is_logged_in(), "Precondition: User should be logged in"
        login_page.header.logout()
        assert not login_page.header.is_logged_in(), "User should be logged out"
        logger.info("User logged out successfully")
