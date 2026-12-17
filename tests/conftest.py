import pytest
from selenium import webdriver

from config.config import config_obj
from pages.login_page import LoginPage


@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    if config_obj.HEADLESS:
        options.add_argument("--headless=new")
        options.add_argument("--window-size=1920,1080")
    if config_obj.IS_INCOGNITO:
        options.add_argument("--incognito")
    chrome_driver = webdriver.Chrome(options=options)
    yield chrome_driver
    chrome_driver.quit()


@pytest.fixture
def login_page(driver):
    return LoginPage(driver).load()
