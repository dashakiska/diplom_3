import allure
import time
from pages.base_page import BasePage
from selenium.webdriver.common.action_chains import ActionChains
from locators.main_page_loc import MainPageLocators
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC



class MainPage(BasePage):

    @allure.step("переход по клику на «Конструктор»")
    def click_constructor_button(self):
        self.find_element(MainPageLocators.CONSTRUCTOR_BUTTON).click()
        
       
    @allure.step("переход по клику на раздел «Лента заказов»")
    def click_order_feed_button(self):
        self.find_element(MainPageLocators.ORDER_FEED_BUTTON).click()
    
    @allure.step("клик на ингредиент")
    def click_ingredient(self):
        self.find_element(MainPageLocators.BUN_INGREDIENT).click()

    @allure.step("закрыть попап")
    def click_x_popup(self):
        self.wait_for_clickable(MainPageLocators.X_DETAILS_INGREDIENT_POPUP).click() 
        self.wait_overlay()

    @allure.step("счетчик ингредиентов")
    def counter_ingred(self):
        return int(self.get_text(MainPageLocators.COUNTER_INGREDIENTS)) 

    @allure.step("попап детали ингридиента")
    def popup_details_ingr(self):
       return self.find_element(MainPageLocators.DETAILS_INGREDIENT_POPUP).is_displayed() 
    
    @allure.step("попап закрыт")
    def popup_closed(self):
       return self.wait_until_invisible(MainPageLocators.DETAILS_INGREDIENT_POPUP)

    #@allure.step("перетащить ингредиент в корзину")
    #def ingr_to_basket(self):
       # source = self.find_element(MainPageLocators.BUN_INGREDIENT)
        #target = self.find_element(MainPageLocators.BASKET)
        #ActionChains(self.driver).click_and_hold(source).move_to_element(target).pause(1).release().perform() 

    @allure.step("перетащить ингредиент в корзину")
    def ingr_to_basket(self):
        source = self.find_element(MainPageLocators.BUN_INGREDIENT)
        target = self.find_element(MainPageLocators.BASKET)
        self.driver.execute_script("""
            var src = arguments[0];
            var dst = arguments[1];
            var dt = {
                data: {},
                setData: function(k,v){ this.data[k]=v; },
                getData: function(k){ return this.data[k]; }
            };
            ['dragstart','dragenter','dragover','drop','dragend'].forEach(function(type){
                var e = new MouseEvent(type, {bubbles:true, cancelable:true});
                Object.defineProperty(e, 'dataTransfer', {value: dt});
                (type==='dragstart'||type==='dragend' ? src : dst).dispatchEvent(e);
            });
        """, source, target)


    @allure.step("current url")
    def current_url(self):
        return self.driver.current_url   
    
    @allure.step("клик Оформить заказ")
    def click_create_order_button(self):
        button = self.find_element(MainPageLocators.CREATE_ORDER_BUTTON)
        self.driver.execute_script("arguments[0].click();", button)

    @allure.step("получение номера заказа из модального окна")
    def get_order_number(self):  
        while self.get_text(MainPageLocators.ORDER_NUMBER_IN_MODAL) == '9999':
            time.sleep(1)
        return self.get_text(MainPageLocators.ORDER_NUMBER_IN_MODAL)    

    @allure.step("закрытие модального окна с номером заказа")
    def close_order_popup(self):
        self.wait_for_clickable(MainPageLocators.ORDER_MODAL_CLOSE).click()
        WebDriverWait(self.driver,10).until(EC.invisibility_of_element_located(MainPageLocators.ORDER_MODAL))
            


    






 