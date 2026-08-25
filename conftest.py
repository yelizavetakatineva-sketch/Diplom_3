import pytest
from selenium import webdriver

from urls import Urls
import requests

from helpers import generate_user_data


@pytest.fixture(params=['chrome', 'firefox'])
def driver(request):
    if request.param == 'chrome':
        browser = webdriver.Chrome()
    else:
        browser = webdriver.Firefox()

    browser.set_window_size(1440, 900)
    browser.get(Urls.BASE_URL)

    yield browser

    browser.quit()

@pytest.fixture
def user_data():
    user = generate_user_data()

    response = requests.post(
        Urls.REGISTER_USER_API,
        json=user
    )

    access_token = response.json()['accessToken']

    yield user

    requests.delete(
        Urls.USER_API,
        headers={'Authorization': access_token}
    )    