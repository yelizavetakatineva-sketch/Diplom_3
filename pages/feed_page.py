import allure

from pages.base_page import BasePage
from pages.locators import FeedPageLocators


class FeedPage(BasePage):

    @allure.step(
        'Get the total number of completed orders'
    )
    def get_total_orders(self):
        return int(
            self.get_text(FeedPageLocators.TOTAL_ORDERS)
        )

    @allure.step(
        'Get the number of orders completed today'
    )
    def get_today_orders(self):
        return int(
            self.get_text(FeedPageLocators.TODAY_ORDERS)
        )

    @allure.step('Get order numbers in progress')
    def get_orders_in_progress(self):
        return self.get_text(
            FeedPageLocators.ORDERS_IN_PROGRESS
        )

    @allure.step(
        'Wait for order #{order_number} to appear in the "In Progress" section'
    )
    def wait_order_in_progress(self, order_number):
        self.wait.until(
            lambda driver: (
                order_number in self.get_orders_in_progress()
            )
        )

    @allure.step(
        'Wait for the total orders counter to increase'
    )
    def wait_total_orders_increase(self, total_before):
        return self.wait_for_number_to_increase(
            FeedPageLocators.TOTAL_ORDERS,
            total_before
        )

    @allure.step(
        'Wait for the today orders counter to increase'
    )
    def wait_today_orders_increase(self, today_before):
        return self.wait_for_number_to_increase(
            FeedPageLocators.TODAY_ORDERS,
            today_before
        )