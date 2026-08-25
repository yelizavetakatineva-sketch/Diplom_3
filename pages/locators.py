from selenium.webdriver.common.by import By


class MainPageLocators:
    CONSTRUCTOR_BUTTON = (
        By.XPATH,
        "//p[text()='Конструктор']"
    )

    ORDER_FEED_BUTTON = (
        By.XPATH,
        "//p[normalize-space()='Лента Заказов']"
    )

    INGREDIENT = (
        By.XPATH,
        "(//a[contains(@href, '/ingredient/')])[1]"
    )

    INGREDIENT_MODAL = (
        By.XPATH,
        "//h2[text()='Детали ингредиента']"
    )

    CLOSE_MODAL_BUTTON = (
        By.XPATH,
        "//h2[text()='Детали ингредиента']"
        "/ancestor::div[contains(@class, 'Modal_modal')]//button"
    )

    INGREDIENT_COUNTER = (
        By.XPATH,
        "(//a[contains(@href, '/ingredient/')])[1]"
        "//p[contains(@class, 'counter_counter')]"
    )

    CONSTRUCTOR_AREA = (
        By.XPATH,
        "//ul[contains(@class, 'BurgerConstructor_basket__list')]"
    )

    ORDER_BUTTON = (
        By.XPATH,
        "//button[text()='Оформить заказ']"
    )

    ORDER_NUMBER = (
        By.XPATH,
        "//p[contains(text(), 'идентификатор заказа')]"
        "/preceding-sibling::h2"
    )

    ORDER_MODAL_CLOSE_BUTTON = (
        By.XPATH,
        "//p[contains(text(), 'идентификатор заказа')]"
        "/ancestor::div[contains(@class, 'Modal_modal')]//button"
    )

    MODAL_OVERLAY = (
        By.XPATH,
        "//div[contains(@class, 'Modal_modal_overlay')]"
    )


class LoginPageLocators:
    EMAIL_INPUT = (
        By.XPATH,
        "//label[text()='Email']/following-sibling::input"
    )

    PASSWORD_INPUT = (
        By.XPATH,
        "//label[text()='Пароль']/following-sibling::input"
    )

    LOGIN_BUTTON = (
        By.XPATH,
        "//button[text()='Войти']"
    )

    MODAL_OVERLAY = (
        By.XPATH,
        "//div[contains(@class, 'Modal_modal_overlay')]"
    )


class FeedPageLocators:
    TOTAL_ORDERS = (
        By.XPATH,
        "//p[contains(text(), 'Выполнено за все время')]"
        "/following-sibling::p"
    )

    TODAY_ORDERS = (
        By.XPATH,
        "//p[contains(text(), 'Выполнено за сегодня')]"
        "/following-sibling::p"
    )

    ORDERS_IN_PROGRESS = (
        By.XPATH,
        "//p[contains(text(), 'В работе')]"
        "/following-sibling::ul"
    )