import allure

from pages.feed_page import FeedPage
from pages.login_page import LoginPage
from pages.main_page import MainPage
from urls import Urls


class TestOrderFeed:

    @allure.title('Увеличение счётчика заказов за всё время')
    def test_total_orders_increases(self, driver, user_data):
        feed_page = FeedPage(driver)
        login_page = LoginPage(driver)
        main_page = MainPage(driver)

        feed_page.open(Urls.FEED_PAGE)
        total_before = feed_page.get_total_orders()

        login_page.open(Urls.LOGIN_PAGE)
        login_page.login(
            user_data['email'],
            user_data['password']
        )
        login_page.wait_for_url(Urls.MAIN_PAGE)


        main_page.add_ingredient_to_order()
        main_page.click_order_button()
        main_page.get_order_number()
        main_page.close_order_modal()

        feed_page.open(Urls.FEED_PAGE)
        total_after = feed_page.get_total_orders()

        assert total_after > total_before

    @allure.title('Увеличение счётчика заказов за сегодня')
    def test_today_orders_increases(self, driver, user_data):
        feed_page = FeedPage(driver)
        login_page = LoginPage(driver)
        main_page = MainPage(driver)

        feed_page.open(Urls.FEED_PAGE)
        today_before = feed_page.get_today_orders()

        login_page.open(Urls.LOGIN_PAGE)
        login_page.login(
            user_data['email'],
            user_data['password']
        )
        login_page.wait_for_url(Urls.MAIN_PAGE)

        main_page.add_ingredient_to_order()
        main_page.click_order_button()
        main_page.get_order_number()
        main_page.close_order_modal()

        feed_page.open(Urls.FEED_PAGE)
        today_after = feed_page.get_today_orders()

        assert today_after > today_before    

    @allure.title('Номер нового заказа появляется в разделе «В работе»')
    def test_order_appears_in_progress(self, driver, user_data):
        feed_page = FeedPage(driver)
        login_page = LoginPage(driver)
        main_page = MainPage(driver)

        login_page.open(Urls.LOGIN_PAGE)
        login_page.login(
            user_data['email'],
            user_data['password']
        )
        login_page.wait_for_url(Urls.MAIN_PAGE)

        main_page.add_ingredient_to_order()
        main_page.click_order_button()

        order_number = main_page.get_order_number()
        main_page.close_order_modal()

        feed_page.open(Urls.FEED_PAGE)
        feed_page.wait_order_in_progress(order_number)

        assert order_number in feed_page.get_orders_in_progress()    

    @allure.title('Номер нового заказа появляется в разделе «В работе»')
    def test_order_appears_in_progress(self, driver, user_data):
        feed_page = FeedPage(driver)
        login_page = LoginPage(driver)
        main_page = MainPage(driver)

        login_page.open(Urls.LOGIN_PAGE)
        login_page.login(
            user_data['email'],
            user_data['password']
        )
        login_page.wait_for_url(Urls.MAIN_PAGE)

        main_page.add_ingredient_to_order()
        main_page.click_order_button()

        order_number = main_page.get_order_number()
        main_page.close_order_modal()

        feed_page.open(Urls.FEED_PAGE)
        feed_page.wait_order_in_progress(order_number)

        assert order_number in feed_page.get_orders_in_progress()    