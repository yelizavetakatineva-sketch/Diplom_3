from pages.base_page import BasePage
from pages.locators import MainPageLocators


class MainPage(BasePage):

    def click_constructor(self):
        self.click(MainPageLocators.CONSTRUCTOR_BUTTON)

    def click_order_feed(self):
        self.click(MainPageLocators.ORDER_FEED_BUTTON)

    def click_ingredient(self):
        self.click(MainPageLocators.INGREDIENT)

    def get_ingredient_modal(self):
        return self.find(MainPageLocators.INGREDIENT_MODAL)

    def close_ingredient_modal(self):
        self.click(MainPageLocators.CLOSE_MODAL_BUTTON)

    def get_ingredient_counter(self):
        return self.get_text(MainPageLocators.INGREDIENT_COUNTER)

    def wait_modal_closed(self):
        return self.wait_until_hidden(
            MainPageLocators.INGREDIENT_MODAL
        )

    def add_ingredient_to_order(self):
        self.drag_and_drop(
            MainPageLocators.INGREDIENT,
            MainPageLocators.CONSTRUCTOR_AREA
        )

    def click_order_button(self):
        self.click(MainPageLocators.ORDER_BUTTON)

    def get_order_number(self):
        self.wait.until(
            lambda driver: self.get_text(MainPageLocators.ORDER_NUMBER) != '9999'
        )
        return self.get_text(MainPageLocators.ORDER_NUMBER).replace('#', '')

    def close_order_modal(self):
        self.click(MainPageLocators.ORDER_MODAL_CLOSE_BUTTON)    