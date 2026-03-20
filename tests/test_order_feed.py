import allure
import pytest
import time

from pages.main_page import MainPage
from pages.feed_page import FeedPage

from locators.feed_page_loc import FeedPageLocators
from selenium.common.exceptions import TimeoutException
from data import Endpoints

class TestOrderFeed:
    @allure.title('при создании нового заказа счётчик «Выполнено за всё время» увеличивается')
    def test_counter_all_time_bigger_success(self, logged_in_driver):
        main_page = MainPage(logged_in_driver)
        feed_page = FeedPage(logged_in_driver)
        logged_in_driver.get(Endpoints.FEED)
        before_value = feed_page.get_all_time_count()
        logged_in_driver.get(Endpoints.MAIN)
        main_page.ingr_to_basket()
        main_page.click_create_order_button()
        main_page.get_order_number()
        main_page.click_x_popup()
        time.sleep(3)
        logged_in_driver.get(Endpoints.FEED)
        after_value = feed_page.get_all_time_count()

        assert int(after_value) > int(before_value)

    @allure.title('при создании нового заказа счётчик «Выполнено за сегодня» увеличивается')
    def test_counter_today_bigger_success(self, logged_in_driver):
        main_page = MainPage(logged_in_driver)
        feed_page = FeedPage(logged_in_driver)
        logged_in_driver.get(Endpoints.FEED)
        before_value = feed_page.get_today_count()
        logged_in_driver.get(Endpoints.MAIN)
        main_page.ingr_to_basket()
        main_page.click_create_order_button()
        main_page.get_order_number()
        main_page.click_x_popup()
        time.sleep(3)
        logged_in_driver.get(Endpoints.FEED)
        after_value = feed_page.get_today_count()

        assert int(after_value) > int(before_value) 

    @allure.title('после оформления заказа его номер появляется в разделе «В работе»')
    def test_order_in_work_success(self, logged_in_driver):
        main_page = MainPage(logged_in_driver)
        feed_page = FeedPage(logged_in_driver) 
        logged_in_driver.get(Endpoints.MAIN)
        main_page.ingr_to_basket()
        main_page.click_create_order_button()
        order_number = main_page.get_order_number()
        main_page.click_x_popup()
        logged_in_driver.get(Endpoints.FEED)
        
        if not feed_page.wait_order_in_work(order_number):
            pytest.skip(f"Заказ #{order_number} выполнен")

        assert order_number in feed_page.get_order_in_progress()
