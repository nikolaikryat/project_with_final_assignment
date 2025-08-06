import time

from .pages.product_page import ProductPage
from .pages.basket_page import BasketPage
from .pages.base_page import BasePage
from .pages.login_page import LoginPage
import pytest

# @pytest.mark.parametrize('promo', ["offer0", "offer1", "offer2",
#                                    "offer3", "offer4", "offer5",
#                                    "offer6", pytest.param("offer7", marks=pytest.mark.xfail), "offer8",
#                                    "offer9"])
# def test_guest_can_add_in_basket(browser, promo):
#     link = f"http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/?promo={promo}"
#     page = ProductPage(browser, link) # инициализация Page Object, передача в конструктор экземпляра драйвера и url адрес
#     page.open()  # открытие страницы
#     page.go_to_add_in_basket() # добавление товара в корзину
#     page.solve_quiz_and_get_code() # подсчет формулы и вывод значения из алерта
#     page.should_be_match_price_and_name() # сравнение на сайте и после добавления в корзину
#     time.sleep(60)
#
# def test_guest_cant_see_success_message_after_adding_product_to_basket(browser):
#     link = "http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/"
#     page = ProductPage(browser, link)
#     page.open()
#     page.go_to_add_in_basket()
#     page.should_not_be_success_message()
#
# def test_guest_cant_see_success_message(browser):
#     link = "http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/"
#     page = ProductPage(browser, link)
#     page.open()
#     page.should_not_be_success_message()
#
# def test_message_disappeared_after_adding_product_to_basket(browser):
#     link = "http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/"
#     page = ProductPage(browser, link)
#     page.open()
#     page.go_to_add_in_basket()
#     page.should_not_be_success_message_disappeared()
#
# def test_guest_should_see_login_link_on_product_page(browser):
#     link = "http://selenium1py.pythonanywhere.com/en-gb/catalogue/the-city-and-the-stars_95/"
#     page = ProductPage(browser, link)
#     page.open()
#     page.should_be_login_link()
#
#
# def test_guest_can_go_to_login_page_from_product_page(browser):
#     link = "http://selenium1py.pythonanywhere.com/en-gb/catalogue/the-city-and-the-stars_95/"
#     page = ProductPage(browser, link)
#     page.open()
#     login_page = page.go_to_login_page()  # выполняем метод страницы — переходим на страницу логина
#     login_page.should_be_login_page()
#
# def test_guest_cant_see_product_in_basket_opened_from_product_page(browser):
#     link = "http://selenium1py.pythonanywhere.com/ru/catalogue/the-city-and-the-stars_95/"
#     page = BasketPage(browser, link)
#     page.open()
#     page.go_to_basket_page()
#     page.should_be_basket_is_empty()
#     page.should_be_basket_is_not_added_position()

class TestUserAddToBasketFromProductPage():
    @pytest.fixture(scope="function", autouse=True)
    def setup(self, browser):
        link = "http://selenium1py.pythonanywhere.com/ru/catalogue/coders-at-work_207/?promo=newYear2019"
        page = LoginPage(browser, link)
        page.open()
        page.go_to_login_page()
        email = str(time.time()) + "@fakemail.org"
        password = str(time.time())
        page.register_new_user(email, password)
        page.should_be_authorized_user()

    def test_user_cant_see_success_message(self, browser):
        link = "http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/"
        page = ProductPage(browser, link)
        page.open()
        page.should_not_be_success_message()

    def test_user_can_add_product_to_basket(self, browser):
        link = f"http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/"
        page = ProductPage(browser, link)  # инициализация Page Object, передача в конструктор экземпляра драйвера и url адрес
        page.open()  # открытие страницы
        page.go_to_add_in_basket()  # добавление товара в корзину
        page.should_be_match_price_and_name()  # сравнение на сайте и после добавления в корзину
