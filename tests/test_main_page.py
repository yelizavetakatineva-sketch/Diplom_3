import allure

from pages.main_page import MainPage
from urls import Urls


class TestMainPage:

    @allure.title('Переход в Ленту заказов')
    def test_open_order_feed(self, driver):
        main_page = MainPage(driver)

        main_page.click_order_feed()
        main_page.wait_for_url(Urls.FEED_PAGE)

        assert main_page.get_current_url() == Urls.FEED_PAGE

    @allure.title('Переход в Конструктор')
    def test_open_constructor(self, driver):
        main_page = MainPage(driver)

        main_page.click_order_feed()
        main_page.wait_for_url(Urls.FEED_PAGE)

        main_page.click_constructor()
        main_page.wait_for_url(Urls.MAIN_PAGE)

        assert main_page.get_current_url() == Urls.MAIN_PAGE

    @allure.title('Открытие окна с деталями ингредиента')
    def test_open_ingredient_modal(self, driver):
        main_page = MainPage(driver)

        main_page.click_ingredient()

        assert main_page.get_ingredient_modal().is_displayed()


    @allure.title('Закрытие окна с деталями ингредиента')
    def test_close_ingredient_modal(self, driver):
        main_page = MainPage(driver)

        main_page.click_ingredient()
        main_page.get_ingredient_modal()

        main_page.close_ingredient_modal()

        assert main_page.wait_modal_closed()    

    @allure.title('Увеличение счётчика ингредиента')
    def test_ingredient_counter(self, driver):
        main_page = MainPage(driver)

        main_page.add_ingredient_to_order()

        assert int(main_page.get_ingredient_counter()) > 0