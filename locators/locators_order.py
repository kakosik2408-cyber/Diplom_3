from selenium.webdriver.common.by import By
from locators.locators_base import BaseLocators

class OrderFeedLocators(BaseLocators):
    """Локаторы для раздела ленты заказов"""
    
    # Счетчики статистики
    STATS_TOTAL_ORDERS = (By.XPATH, "//p[contains(text(), 'Выполнено за все время')]/following-sibling::p[contains(@class, 'text_type_digits-large')]")
    STATS_TODAY_ORDERS = (By.XPATH, "//p[contains(text(), 'Выполнено за сегодня:')]/following-sibling::p[contains(@class, 'text_type_digits-large')]")
    
    # Заказы в работе
    ORDER_NUMBERS_IN_PROGRESS = (By.XPATH, "(//li[@class='text text_type_digits-default mb-2'])")
    
    # Создание заказа
    BUTTON_CREATE_ORDER = (By.XPATH, "//button[contains(text(), 'Оформить заказ')]")
    
    # Модальное окно заказа
    MODAL_ORDER_NUMBER = (By.XPATH, "//h2[contains(@class, 'Modal_modal__title__2L34m') and contains(@class, 'text_type_digits-large')]")
    MODAL_ORDER_CLOSE = (By.XPATH, '//button[contains(@class, "Modal_modal__close__TnseK")]')
    MODAL_ORDER_OVERLAY = (By.XPATH, "//div[contains(@class, 'Modal_modal_overlay__x2ZCr')]")
    MODAL_ORDER_WINDOW = (By.XPATH, "//div[contains(@class, 'Modal_modal__P3_V5')]")