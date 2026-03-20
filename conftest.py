import pytest
import requests
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from data import main_site, Endpoints, Credentials
from locators.main_page_loc import MainPageLocators
from locators.login_page_loc import LoginPageLocators
from pages.login_page import LoginPage

@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    browser_name = request.param

    if browser_name == "chrome":
        options = ChromeOptions()
        options.add_argument("--window-size=1600,900")
        browser = webdriver.Chrome(options=options)

    elif browser_name == "firefox":
        options = FirefoxOptions()
        browser = webdriver.Firefox(options=options)
        browser.set_window_size(1600, 900)

    browser.get(main_site)
    WebDriverWait(browser, 10).until(EC.invisibility_of_element_located(MainPageLocators.MODAL_OVERLAY))
    yield browser
    browser.quit()

@pytest.fixture()
def login(driver):
    login_page = LoginPage(driver)
    login_page.go_to(Endpoints.LOGIN)
    login_page.wait_until(EC.invisibility_of_element_located(MainPageLocators.MODAL_OVERLAY))
    login_page.login(Credentials.email, Credentials.password)
    return driver

@pytest.fixture()
def logged_in_driver(login):
    return login    