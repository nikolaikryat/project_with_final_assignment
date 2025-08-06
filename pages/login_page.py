from .base_page import BasePage
from .locators import LoginPageLocators
from .locators import MainPageLocators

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

    def go_to_login_page(self):
        link = self.browser.find_element(*MainPageLocators.LOGIN_LINK)
        link.click()
        return LoginPage(browser=self.browser, url=self.browser.current_url)

    def register_new_user(self, email, password):
        self.browser.find_element(*LoginPageLocators.LOGIN_REG_INPUT).send_keys(email)
        self.browser.find_element(*LoginPageLocators.PASS_REG_INPUT_1).send_keys(password)
        self.browser.find_element(*LoginPageLocators.PASS_REG_INPUT_2).send_keys(password)
        self.browser.find_element(*LoginPageLocators.LOGIN_BUTTON).click()

