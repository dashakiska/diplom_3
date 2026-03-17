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
    driver.get(Endpoints.LOGIN)
    WebDriverWait(driver, 10).until(EC.invisibility_of_element_located(MainPageLocators.MODAL_OVERLAY))
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located(LoginPageLocators.EMAIL)).send_keys(Credentials.email)
    driver.find_element(*LoginPageLocators.PASSWORD).send_keys(Credentials.password)
    button = WebDriverWait(driver,10).until(EC.presence_of_element_located(LoginPageLocators.ENTER_BUTTON))
    driver.execute_script("arguments[0].click();", button)
    WebDriverWait(driver, 10).until(EC.url_to_be(main_site))
    return driver

@pytest.fixture()
def logged_in_driver(login):
    return login    