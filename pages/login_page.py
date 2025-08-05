from .base_page import BasePage
from .locators import LoginPageLocators

import time


class LoginPage(BasePage):
    def should_be_login_page(self):
        self.should_be_login_url()
        self.should_be_login_form()
        self.should_be_register_form()

    def should_be_login_url(self):
        assert "login" in self.browser.current_url, "'Login' is not presented in link"

    def should_be_login_form(self):
        assert self.is_element_present(*LoginPageLocators.LOGIN_LOCATOR), "Login locator is not presented"

    def should_be_register_form(self):
        assert self.is_element_present(*LoginPageLocators.REG_LOCATOR), "Register locator is not presented"

    def register_new_user(email, password):
        email = str(time.time()) + "@fakemail.org"
        password = str(time.time()) + "123"