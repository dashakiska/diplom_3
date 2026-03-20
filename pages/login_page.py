import allure
import time

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
from locators.feed_page_loc import FeedPageLocators
from selenium.common.exceptions import TimeoutException
from locators.login_page_loc import LoginPageLocators
from data import Endpoints

class LoginPage(BasePage):
  
    @allure.step("нажать кнопку войти")
    def click_enter_button(self):
        button = self.find_element(LoginPageLocators.ENTER_BUTTON)
        self.execute_script("arguments[0].click();", button)

    @allure.step("войти в аккаунт")
    def login(self, email, password):
        self.send_keys(LoginPageLocators.EMAIL, email)
        self.send_keys(LoginPageLocators.PASSWORD, password)
        self.click_enter_button()
        self.wait_until(EC.url_to_be(Endpoints.MAIN), timeout=10)

