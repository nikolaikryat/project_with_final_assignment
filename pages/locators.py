from selenium.webdriver.common.by import By


class MainPageLocators():
    LOGIN_LINK = (By.CSS_SELECTOR, "#login_link")
    USER_ICON = (By.CSS_SELECTOR, ".icon-user")

class LoginPageLocators():
    LOGIN_LOCATOR = (By.CSS_SELECTOR, "#login_form > h2")
    REG_LOCATOR = (By.CSS_SELECTOR, "#register_form > h2")

    LOGIN_REG_INPUT = (By.CSS_SELECTOR, "#id_registration-email")
    PASS_REG_INPUT_1 = (By.CSS_SELECTOR, "#id_registration-password1")
    PASS_REG_INPUT_2 = (By.CSS_SELECTOR, "#id_registration-password2")
    LOGIN_BUTTON = (By.CSS_SELECTOR, "#register_form > button")

class ProductPageLocators():
    PRODUCT_NAME = (By.CSS_SELECTOR, "#content_inner > article > div.row > div.col-sm-6.product_main > h1")
    PRODUCT_PRICE = (By.CSS_SELECTOR, "#content_inner > article > div.row > div.col-sm-6.product_main > p.price_color")
    ADD_BUTTON = (By.CSS_SELECTOR, "#add_to_basket_form > button")
    PRODUCT_NAME_AFTER_ADD = (By.CSS_SELECTOR, "#messages > div:nth-child(1) > div > strong")
    PRODUCT_PRICE_AFTER_ADD = (By.CSS_SELECTOR, "#messages > div.alert.alert-safe.alert-noicon.alert-info.fade.in > div > p:nth-child(1) > strong")
    SUCCESS_MESSAGE = (By.CSS_SELECTOR, "#messages > div:nth-child(1) > div")
    LOGIN_LINK = (By.CSS_SELECTOR, "#login_link")

class BasketPageLocators():
    BASKET_LINK = (By.CSS_SELECTOR, "#default > header > div.page_inner > div > div.basket-mini.pull-right.hidden-xs > span > a")
    BASKET_EMPTY_STATUS = (By.CSS_SELECTOR, "#content_inner > p")
    BASKET_ADDED_STATUS = (By.CSS_SELECTOR, "#messages > div:nth-child(1)")
