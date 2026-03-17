from selenium.webdriver.common.by import By

class LoginPageLocators:
    EMAIL = [By.XPATH, "//label[contains(text(),'Email')]/following-sibling::input"]
    PASSWORD = [By.XPATH, "//input[@type='password']"]
    NAME = [By.NAME, "name"]
    REG_BUTTON = (By.XPATH, "//a[@href='/register']") #Кнопка зарегистрироваться
    REGISTER_BUTTON = (By.XPATH, "//button[text()='Зарегистрироваться']") #Кнопка зарегистрироваться на форме регистрации
    ENTER_BUTTON = (By.XPATH, "//button[text()='Войти']") #Кнопка Войти на странице /login (main_site->Войти в аккаунт)
    RECOVER_LOGIN_LINK = (By.XPATH, "//a[text()='Войти']") #Кнопка Войти на восстановлении пароля
    RECOVER_PASSWORD = (By.XPATH, "//a[text()='Восстановить пароль']") #Кнопка восстaновить пароль
