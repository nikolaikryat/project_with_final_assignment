from .locators import BasketPageLocators
from .base_page import BasePage

class BasketPage(BasePage):

    def should_be_basket_is_empty(self):
        assert self.is_element_present(*BasketPageLocators.BASKET_EMPTY_STATUS), "There something in the basket"

    def should_be_basket_is_not_added_position(self):
        assert self.is_not_element_present(*BasketPageLocators.BASKET_ADDED_STATUS), "There something in the basket"