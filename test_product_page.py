import time

from .pages.product_page import ProductPage

def test_guest_can_add_in_basket(browser):
    link = "http://selenium1py.pythonanywhere.com/catalogue/the-shellcoders-handbook_209/?promo=newYear"
    page = ProductPage(browser, link) # инициализируем Page Object, передаем в конструктор экземпляр драйвера и url адрес
    page.open()  # открываем страницу
    page.go_to_add_in_basket()
    page.solve_quiz_and_get_code()
    page.should_be_match_price_and_name()



