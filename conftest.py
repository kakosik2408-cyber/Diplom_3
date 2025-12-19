import pytest
from selenium import webdriver
import requests
from faker import Faker
from url import Urls
from pages.pages_base import BasePage

def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default="chrome")


@pytest.fixture
def driver(request):
    browser_type = request.config.getoption("--browser")
    
    if browser_type == "chrome":
        driver_instance = webdriver.Chrome()
    elif browser_type == "firefox":
        driver_instance = webdriver.Firefox()
    else:
        raise ValueError(f"Браузер {browser_type} не поддерживается")
    
    driver_instance.implicitly_wait(10)
    driver_instance.maximize_window()
    
    yield driver_instance
    
    driver_instance.quit()


@pytest.fixture
def user_credentials():
    """Создание тестового пользователя"""
    fake = Faker(locale='ru_RU')
    
    credentials = {
        "email": fake.email(),
        "password": fake.password(),
        "name": fake.first_name()
    }
    
    requests.post(Urls.CREATE_USER_API, json=credentials)
    
    return credentials


@pytest.fixture
def authorized_driver(driver, user_credentials):
    """Браузер с авторизованным пользователем"""
    driver.get(Urls.MAIN_PAGE)
    
    page = BasePage(driver)
    page.perform_login(user_credentials["email"], user_credentials["password"])
    
    yield driver