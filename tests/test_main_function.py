import allure
import pytest

from pages.main_page import MainPage

from locators.main_page_loc import MainPageLocators
from data import Endpoints

class TestMainFunctions:
    @allure.title('переход по клику на «Конструктор»')
    def test_click_constructor(self, driver):
        main_page = MainPage(driver)
        main_page.click_order_feed_button()
        main_page.click_constructor_button()

        assert Endpoints.MAIN == main_page.current_url()

    @allure.title('переход по клику на раздел «Лента заказов»')
    def test_click_order_feed(self, driver):
        main_page = MainPage(driver)
        main_page.click_order_feed_button()

        assert Endpoints.FEED in main_page.current_url()    

    @allure.title('если кликнуть на ингредиент, появится всплывающее окно с деталями')
    def test_popup(self, driver):
        main_page = MainPage(driver)
        main_page.click_ingredient()

        assert main_page.popup_details_ingr() 

    @allure.title('всплывающее окно закрывается кликом по крестику')
    def test_x_popup(self, driver):
        main_page = MainPage(driver)
        main_page.click_ingredient()
        main_page.click_x_popup()

        assert main_page.popup_closed()  

    @allure.title('при добавлении ингредиента в заказ счётчик этого ингредиента увеличивается')
    def test_check_counter(self, driver):
        main_page = MainPage(driver)
        start_value = main_page.counter_ingred()
        main_page.ingr_to_basket()
        finish_value = main_page.counter_ingred()
        
        assert int(finish_value) > int(start_value)           
