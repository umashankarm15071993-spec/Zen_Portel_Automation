import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../")))

from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from Zen_Portel.pages.LoginPagePOM import LoginPagePom
from Zen_Portel.utilites.driverfactory import Config
import pytest

@pytest.fixture
def setup():
    driver = Config().setup()
    WebDriverWait(driver, 10)
    yield driver
    driver.quit()

class TestLoginPage:

    def test_valid_login(self,setup):
        driver = setup
        login_page=LoginPagePom(driver)
        login_page.enter_username("umashankarm15071993@gmail.com")
        login_page.enter_password("Testing@123")
        login_page.click_sign()
        WebDriverWait(driver, 5).until(
            EC.url_contains("dashboard")
        )
        assert "dashboard" in driver.current_url
        login_page.click_logout_dropdown()
        login_page.click_logout_btn()


    def test_email_textbox_empty(self,setup):
        driver = setup
        login_page = LoginPagePom(driver)
        login_page.enter_username("")
        login_page.enter_password("Testing@123")
        login_page.click_sign()
        assert "Email required!" in login_page.email_field_empty_error_message()


    def test_empty_fields_login(self,setup):
        driver = setup
        login_page=LoginPagePom(driver)
        login_page.enter_username("")
        login_page.enter_password("")
        login_page.click_sign()
        assert "Email and password required!" in login_page.empty_fields_error_message()

    def test_invalid_password(self,setup):
        driver = setup
        login_page = LoginPagePom(driver)
        login_page.enter_username("umashankarm15071993@gmail.com")
        login_page.enter_password("Testing")
        login_page.click_sign()
        assert "*Incorrect password!" in login_page.incorrect_password_error_message()

    def test_invalid_email(self,setup):
        driver = setup
        login_page = LoginPagePom(driver)
        login_page.enter_username("abc@gmail.com")
        login_page.enter_password("Testing@123")
        login_page.click_sign()
        assert "*Invalid email" in login_page.incorrect_email_error_message()

    def test_password_textbox_empty(self,setup):
        driver = setup
        login_page = LoginPagePom(driver)
        login_page.enter_username("umashankarm15071993@gmail.com")
        login_page.enter_password("")
        login_page.click_sign()
        assert "Password required!" in login_page.password_field_empty_error_message()

    def test_password_masking(self,setup):
        driver = setup
        login_page=LoginPagePom(driver)
        mask=login_page.password_masking()
        assert mask == "password"

    def test_remember_me_checkbox_default(self,setup):
        driver = setup
        login_page=LoginPagePom(driver)
        clk=login_page.checkbox_selected()
        assert clk is False

    def test_remember_me_checkbox_enabled(self,setup):
        driver = setup
        login_page=LoginPagePom(driver)
        login_page.checkbox_selected()
        assert login_page.checkbox_enabled() is True

    def test_forgot_password_enabled(self,setup):
        driver = setup
        login_page=LoginPagePom(driver)
        login_page.forgot_password()
        assert "forgot" in driver.current_url

    def test_forgot_displayed(self,setup):
        driver = setup
        login_page=LoginPagePom(driver)
        fr_display=login_page.forgot_password_displayed()
        assert fr_display is True

    def test_forgot_password_email_value(self,setup):
        driver = setup
        login_page=LoginPagePom(driver)
        login_page.enter_username("abc@gmail.com")
        login_page.forgot_password()
        WebDriverWait(driver, 5).until(
            EC.url_contains("forgot-password")
        )
        assert login_page.get_forget_password_email_value() != ""


    def test_forgot_password_email_type(self,setup):
        driver = setup
        login_page = LoginPagePom(driver)
        login_page.forgot_password()
        assert login_page.get_forget_password_email_type() != "text"


    def test_sign_in_button(self,setup):
        driver = setup
        login_page=LoginPagePom(driver)
        assert login_page.is_signin_visible()
        assert login_page.is_signin_enabled()
        assert login_page.get_signin_text() == "Sign in"
        login_page.click_sign()
        assert login_page.empty_fields_error_message() == "Email and password required!"


    def test_logout_button(self,setup):
        driver = setup
        login_page=LoginPagePom(driver)
        login_page.enter_username("umashankarm15071993@gmail.com")
        login_page.enter_password("Testing@123")
        login_page.click_sign()
        login_page.click_logout_dropdown()
        login_page.click_logout_btn()
        login_page.click_back()
        assert "login" in driver.current_url

    def test_logout_button_position(self,setup):
        driver = setup
        login_page = LoginPagePom(driver)
        login_page.enter_username("umashankarm15071993@gmail.com")
        login_page.enter_password("Testing@123")
        login_page.click_sign()
        login_page.click_logout_dropdown()
        option=login_page.get_logout_options()
        assert option[-1] == "Log out"










