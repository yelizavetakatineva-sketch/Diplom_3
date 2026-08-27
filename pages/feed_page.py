import allure
from selenium.webdriver.support.ui import WebDriverWait

from pages.base_page import BasePage
from pages.locators import FeedPageLocators


class FeedPage(BasePage):

    @allure.step(
        'Получить количество выполненных заказов за всё время'
    )
    def get_total_orders(self):
        return int(
            self.get_text(FeedPageLocators.TOTAL_ORDERS)
        )

    @allure.step(
        'Получить количество выполненных заказов за сегодня'
    )
    def get_today_orders(self):
        return int(
            self.get_text(FeedPageLocators.TODAY_ORDERS)
        )

    @allure.step('Получить номера заказов в работе')
    def get_orders_in_progress(self):
        return self.get_text(
            FeedPageLocators.ORDERS_IN_PROGRESS
        )

    @allure.step(
        'Дождаться заказа №{order_number} в разделе «В работе»'
    )
    def wait_order_in_progress(self, order_number):
        self.wait.until(
            lambda driver: (
                order_number in self.get_orders_in_progress()
            )
        )

    @allure.step(
        'Дождаться увеличения счётчика заказов за всё время'
    )
    def wait_total_orders_increase(self, total_before):
        WebDriverWait(
            self.driver,
            30,
            poll_frequency=2
        ).until(
            lambda driver: (
                driver.refresh() or self.get_total_orders()
            ) > total_before
        )

        return self.get_total_orders()

    @allure.step(
        'Дождаться увеличения счётчика заказов за сегодня'
    )
    def wait_today_orders_increase(self, today_before):
        WebDriverWait(
            self.driver,
            30,
            poll_frequency=2
        ).until(
            lambda driver: (
                driver.refresh() or self.get_today_orders()
            ) > today_before
        )

        return self.get_today_orders()