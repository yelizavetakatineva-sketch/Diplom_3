from pages.base_page import BasePage
from pages.locators import FeedPageLocators


class FeedPage(BasePage):

    def get_total_orders(self):
        return int(self.get_text(FeedPageLocators.TOTAL_ORDERS))

    def get_today_orders(self):
        return int(self.get_text(FeedPageLocators.TODAY_ORDERS))

    def get_orders_in_progress(self):
        return self.get_text(FeedPageLocators.ORDERS_IN_PROGRESS)

    def wait_order_in_progress(self, order_number):
        self.wait.until(
            lambda driver: order_number in self.get_orders_in_progress()
        )

    def wait_order_in_progress(self, order_number):
        self.wait.until(
            lambda driver: order_number in self.get_orders_in_progress()
        )    