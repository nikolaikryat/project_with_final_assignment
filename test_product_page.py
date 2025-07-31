import time

from .pages.product_page import ProductPage
import pytest

@pytest.mark.parametrize('promo', ["offer0", "offer1", "offer2",
                                   "offer3", "offer4", "offer5",
                                   "offer6", pytest.param("offer7", marks=pytest.mark.xfail), "offer8",
                                   "offer9"])
def test_guest_can_add_in_basket(browser, promo):
    link = f"http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/?promo={promo}"
    page = ProductPage(browser, link) # инициализация Page Object, передача в конструктор экземпляра драйвера и url адрес
    page.open()  # открытие страницы
    page.go_to_add_in_basket() # добавление товара в корзину
    page.solve_quiz_and_get_code() # подсчет формулы и вывод значения из алерта
    page.should_be_match_price_and_name() # сравнение на сайте и после добавления в корзину
    time.sleep(60)

def test_guest_cant_see_success_message_after_adding_product_to_basket(browser):
    link = "http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/"
    page = ProductPage(browser, link)
    page.open()
    page.go_to_add_in_basket()
    page.should_not_be_success_message()

def test_guest_cant_see_success_message(browser):
    link = "http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/"
    page = ProductPage(browser, link)
    page.open()
    page.should_not_be_success_message()

def test_message_disappeared_after_adding_product_to_basket(browser):
    link = "http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/"
    page = ProductPage(browser, link)
    page.open()
    page.go_to_add_in_basket()
    page.should_not_be_success_message_disappeared()