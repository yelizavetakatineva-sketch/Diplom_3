import allure
from selenium.webdriver.support.ui import WebDriverWait

from pages.base_page import BasePage
from pages.locators import MainPageLocators


class MainPage(BasePage):

    @allure.step('Перейти в «Конструктор»')
    def click_constructor(self):
        self.click(MainPageLocators.CONSTRUCTOR_BUTTON)

    @allure.step('Перейти в «Ленту заказов»')
    def click_order_feed(self):
        self.click(MainPageLocators.ORDER_FEED_BUTTON)

    @allure.step('Открыть карточку ингредиента')
    def click_ingredient(self):
        self.click(MainPageLocators.INGREDIENT)

    @allure.step('Получить окно с деталями ингредиента')
    def get_ingredient_modal(self):
        return self.find(MainPageLocators.INGREDIENT_MODAL)

    @allure.step('Закрыть окно с деталями ингредиента')
    def close_ingredient_modal(self):
        self.click(MainPageLocators.CLOSE_MODAL_BUTTON)

    @allure.step('Получить значение счётчика ингредиента')
    def get_ingredient_counter(self):
        return self.get_text(MainPageLocators.INGREDIENT_COUNTER)

    @allure.step('Дождаться закрытия окна с деталями ингредиента')
    def wait_modal_closed(self):
        return self.wait_until_hidden(
            MainPageLocators.INGREDIENT_MODAL
        )

    @allure.step('Добавить ингредиент в заказ')
    def add_ingredient_to_order(self):
        self.drag_and_drop(
            MainPageLocators.INGREDIENT,
            MainPageLocators.CONSTRUCTOR_AREA
        )

    @allure.step('Нажать кнопку «Оформить заказ»')
    def click_order_button(self):
        order_button = self.find(MainPageLocators.ORDER_BUTTON)
        self.driver.execute_script(
            'arguments[0].click();',
            order_button
        )

    @allure.step('Получить номер созданного заказа')
    def get_order_number(self):
        WebDriverWait(self.driver, 30).until(
            lambda driver: self.get_text(
                MainPageLocators.ORDER_NUMBER
            ) != '9999'
        )
        return self.get_text(
            MainPageLocators.ORDER_NUMBER
        ).replace('#', '')    

    @allure.step('Закрыть окно созданного заказа')
    def close_order_modal(self):
        close_button = self.find(
            MainPageLocators.ORDER_MODAL_CLOSE_BUTTON
        )
        self.driver.execute_script(
            'arguments[0].click();',
            close_button
        )