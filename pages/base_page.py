import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver import ActionChains
from selenium.webdriver.support import expected_conditions as EC
from locators.main_page_loc import MainPageLocators


class BasePage:
    def __init__(self, driver):
        self.driver = driver

    
    @allure.step("Найти элемент")
    def find_element(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))

    @allure.step("Ожидание кликабельности")
    def wait_for_clickable(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(EC.element_to_be_clickable(locator))  
    
    @allure.step("получение текста")
    def get_text(self, locator):
        return self.find_element(locator).text  
    
    @allure.step("ожидать, пока элемент не станет невидимым")
    def wait_until_invisible(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(EC.invisibility_of_element_located(locator))    

    @allure.step("ожидание исчезновения оверлея")
    def wait_overlay(self, timeout=10):
        WebDriverWait(self.driver, timeout).until(EC.invisibility_of_element_located(MainPageLocators.MODAL_OVERLAY))

    @allure.step("ожидать пока")
    def wait_until(self, condition, timeout=10):
        return WebDriverWait(self.driver, timeout).until(condition)
    
    @allure.step("ввести текст")
    def send_keys(self, locator, text):
        self.find_element(locator).clear()
        self.find_element(locator).send_keys(text)

    @allure.step("для js")
    def execute_script(self, script, *args):
        return self.driver.execute_script(script, *args)

    @allure.step("найти все элементы")
    def find_elements(self, locator):
        return self.driver.find_elements(*locator)

    @allure.step("перейти на страницу")
    def go_to(self, url):
        self.driver.get(url)   
              
        