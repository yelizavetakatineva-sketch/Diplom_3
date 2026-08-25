from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open(self, url):
        self.driver.get(url)

    def click(self, locator):
        element = self.wait.until(
            EC.element_to_be_clickable(locator)
        )
        element.click()

    def find(self, locator):
        return self.wait.until(
            EC.visibility_of_element_located(locator)
        )

    def get_text(self, locator):
        return self.find(locator).text

    def wait_for_url(self, url):
        self.wait.until(EC.url_to_be(url))

    def get_current_url(self):
        return self.driver.current_url

    def wait_until_hidden(self, locator):
        return self.wait.until(
            EC.invisibility_of_element_located(locator)
        )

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

    def wait_until_all_hidden(self, locator):
        self.wait.until(
            lambda driver: not any(
                element.is_displayed()
                for element in driver.find_elements(*locator)
            )
        )    