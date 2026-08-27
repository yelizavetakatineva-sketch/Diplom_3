import allure

from pages.base_page import BasePage
from pages.locators import LoginPageLocators


class LoginPage(BasePage):

    @allure.step('Авторизоваться с email {email}')
    def login(self, email, password):
        self.find(LoginPageLocators.EMAIL_INPUT).send_keys(email)
        self.find(LoginPageLocators.PASSWORD_INPUT).send_keys(password)

        self.wait_until_all_hidden(LoginPageLocators.MODAL_OVERLAY)
        self.click(LoginPageLocators.LOGIN_BUTTON)