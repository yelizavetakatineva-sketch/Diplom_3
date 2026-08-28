import allure
from selenium.common.exceptions import ElementClickInterceptedException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:

    DEFAULT_TIMEOUT = 10
    EXTENDED_TIMEOUT = 30
    POLL_FREQUENCY = 2

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, self.DEFAULT_TIMEOUT)

    @allure.step('Открыть страницу {url}')
    def open(self, url):
        self.driver.get(url)

    @allure.step('Нажать на элемент')
    def click(self, locator):
        element = self.wait.until(
            EC.element_to_be_clickable(locator)
        )

        try:
            element.click()
        except ElementClickInterceptedException:
            self.driver.execute_script(
                'arguments[0].click();',
                element
            )

    @allure.step('Найти видимый элемент')
    def find(self, locator):
        return self.wait.until(
            EC.visibility_of_element_located(locator)
        )

    @allure.step('Получить текст элемента')
    def get_text(self, locator):
        return self.find(locator).text

    @allure.step('Дождаться изменения текста элемента')
    def wait_for_text_to_change(self, locator, initial_text):
        WebDriverWait(
            self.driver,
            self.EXTENDED_TIMEOUT
        ).until(
            lambda driver: self.get_text(locator) != initial_text
        )

        return self.get_text(locator)

    @allure.step('Дождаться увеличения числового значения элемента')
    def wait_for_number_to_increase(self, locator, initial_number):
        WebDriverWait(
            self.driver,
            self.EXTENDED_TIMEOUT,
            poll_frequency=self.POLL_FREQUENCY
        ).until(
            lambda driver: (
                driver.refresh() or int(self.get_text(locator))
            ) > initial_number
        )

        return int(self.get_text(locator))

    @allure.step('Дождаться перехода на страницу {url}')
    def wait_for_url(self, url):
        self.wait.until(EC.url_to_be(url))

    @allure.step('Получить текущий URL')
    def get_current_url(self):
        return self.driver.current_url

    @allure.step('Дождаться исчезновения элемента')
    def wait_until_hidden(self, locator):
        return self.wait.until(
            EC.invisibility_of_element_located(locator)
        )

    @allure.step('Перетащить ингредиент в конструктор')
    def drag_and_drop(self, source_locator, target_locator):
        source = self.find(source_locator)
        target = self.find(target_locator)

        self.driver.execute_script("""
            const data = new DataTransfer();

            arguments[0].dispatchEvent(
                new DragEvent('dragstart', {bubbles: true, dataTransfer: data})
            );

            arguments[1].dispatchEvent(
                new DragEvent('dragover', {bubbles: true, dataTransfer: data})
            );

            arguments[1].dispatchEvent(
                new DragEvent('drop', {bubbles: true, dataTransfer: data})
            );

            arguments[0].dispatchEvent(
                new DragEvent('dragend', {bubbles: true, dataTransfer: data})
            );
        """, source, target)

    @allure.step('Дождаться исчезновения всех элементов')
    def wait_until_all_hidden(self, locator):
        self.wait.until(
            lambda driver: not any(
                element.is_displayed()
                for element in driver.find_elements(*locator)
            )
        )