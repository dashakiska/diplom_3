import allure
import time

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
from locators.feed_page_loc import FeedPageLocators
from selenium.common.exceptions import TimeoutException
from selenium.common.exceptions import StaleElementReferenceException

class FeedPage(BasePage):

    @allure.step("получить счётчик Выполнено за все время")
    def get_all_time_count(self):
        return self.get_text(FeedPageLocators.ALL_TIME_ORDER_COUNT)
    
    @allure.step("получить счётчик Выполнено за сегодня")
    def get_today_count(self):
        return self.get_text(FeedPageLocators.TODAY_ORDER_COUNT)
    
    @allure.step("получить номер заказа в работе")
    def get_order_in_progress(self):
        try:
            elements = self.find_elements(FeedPageLocators.ORDER_IN_WORK)
            return [el.text.strip() for el in elements if el.text.strip()]
        except StaleElementReferenceException:
            return []

    @allure.step("ожидание появления заказа в работе")
    def wait_order_in_work(self, order_number):
        from selenium.common.exceptions import TimeoutException
        try:
            self.wait_until(lambda d: order_number in self.get_order_in_progress())
            return order_number in self.get_order_in_progress()
        except TimeoutException:
            return False

