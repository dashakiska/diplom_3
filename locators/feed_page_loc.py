from selenium.webdriver.common.by import By

class FeedPageLocators:
    ALL_TIME_ORDER_COUNT = (By.XPATH, "//p[text()='Выполнено за все время:']/following-sibling::p")
    TODAY_ORDER_COUNT = (By.XPATH, "//p[text()='Выполнено за сегодня:']/following-sibling::p")
    ORDER_IN_WORK = (By.XPATH, '//ul[contains(@class, "orderListReady")]/li')     