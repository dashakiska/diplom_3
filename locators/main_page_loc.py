from selenium.webdriver.common.by import By

class MainPageLocators:
    CONSTRUCTOR_BUTTON = (By.XPATH, './/p[text()= "Конструктор"]') # Кнопка конструктор на главной
    ORDER_FEED_BUTTON = (By.XPATH, './/p[text()= "Лента Заказов"]')# Кнопка Лента заказов на главной
    BUN_INGREDIENT = (By.XPATH, './/p[text()= "Флюоресцентная булка R2-D3"]') # Флюоресцентная булка
    DETAILS_INGREDIENT_POPUP = (By.XPATH, './/h2[text()= "Детали ингредиента"]') # Попап детали ингредиента 
    X_DETAILS_INGREDIENT_POPUP = (By.XPATH, './/button[contains(@class, "modal__close")]') # кркстик на попапе Детали ингредиента
    COUNTER_INGREDIENTS = (By.XPATH, './/p[contains(@class, "counter__num")]') # Счетчик ингредиентов
    LOG_TO_ACC_BUTTON = (By.XPATH,"//button[text()='Войти в аккаунт']") #Кнопка Войти в аккаунт
    ACCOUNT_BUTTON = (By.XPATH, "//p[text()='Личный Кабинет']") #Кнопка личного кабинета на главной странице
    BASKET = (By.XPATH, '//ul[contains(@class, "BurgerConstructor_basket")]')
    PLACE_ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")
    ORDER_NUMBER_IN_MODAL = (By.CLASS_NAME, "Modal_modal__title_shadow__3ikwq")
    ORDER_MODAL_CLOSE = (By.XPATH, "//button[contains(@class,'Modal_modal__close')]")
    CREATE_ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")
    ORDER_MODAL = (By.XPATH, "//div[contains(@class,'Modal_modal')]")
    MODAL_OVERLAY = (By.CLASS_NAME, "Modal_modal_overlay__x2ZCr")
    
    

