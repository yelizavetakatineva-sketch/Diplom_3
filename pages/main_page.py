import allure

from pages.base_page import BasePage
from pages.locators import MainPageLocators


class MainPage(BasePage):

    @allure.step('Navigate to the Constructor')
    def click_constructor(self):
        self.click(MainPageLocators.CONSTRUCTOR_BUTTON)

    @allure.step('Navigate to the Order Feed')
    def click_order_feed(self):
        self.click(MainPageLocators.ORDER_FEED_BUTTON)

    @allure.step('Open the ingredient card')
    def click_ingredient(self):
        self.click(MainPageLocators.INGREDIENT)

    @allure.step('Get the ingredient details modal')
    def get_ingredient_modal(self):
        return self.find(MainPageLocators.INGREDIENT_MODAL)

    @allure.step('Close the ingredient details modal')
    def close_ingredient_modal(self):
        self.click(MainPageLocators.CLOSE_MODAL_BUTTON)

    @allure.step('Get the ingredient counter value')
    def get_ingredient_counter(self):
        return self.get_text(MainPageLocators.INGREDIENT_COUNTER)

    @allure.step('Wait for the ingredient details modal to close')
    def wait_modal_closed(self):
        return self.wait_until_hidden(
            MainPageLocators.INGREDIENT_MODAL
        )

    @allure.step('Add an ingredient to the order')
    def add_ingredient_to_order(self):
        self.drag_and_drop(
            MainPageLocators.INGREDIENT,
            MainPageLocators.CONSTRUCTOR_AREA
        )

    @allure.step('Click the "Place Order" button')
    def click_order_button(self):
        self.click(MainPageLocators.ORDER_BUTTON)

    @allure.step('Get the created order number')
    def get_order_number(self):
        order_number = self.wait_for_text_to_change(
            MainPageLocators.ORDER_NUMBER,
            '9999'
        )

        return order_number.replace('#', '')

    @allure.step('Close the created order modal')
    def close_order_modal(self):
        self.click(MainPageLocators.ORDER_MODAL_CLOSE_BUTTON)