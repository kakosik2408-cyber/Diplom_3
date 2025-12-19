from pages.pages_base import BasePage 
import allure
from locators.locators_order import OrderFeedLocators

class OrderPage(BasePage):

    def __init__(self, driver, timeout=10):
        super().__init__(driver, timeout=20)
        self.order_locators = OrderFeedLocators()
    
    # --- Добавление ингредиентов и создание заказа ---
    @allure.step('Добавить ингредиенты в конструктор')
    def add_ingredients(self):
        self.drag_ingredient(self.locators.INGREDIENT_FLUORESCENT_BUN, 
                            self.locators.BURGER_CONSTRUCTOR_AREA)
        self.drag_ingredient(self.locators.INGREDIENT_SAUCE, 
                            self.locators.BURGER_CONSTRUCTOR_AREA)
    
    @allure.step('Создать заказ')
    def create_order(self):
        self.wait_until_clickable(self.order_locators.BUTTON_CREATE_ORDER)
        self.click_element(self.order_locators.BUTTON_CREATE_ORDER)
    
    @allure.step('Получить номер созданного заказа')
    def get_order_number(self):
        self.wait_until_visible(self.order_locators.MODAL_ORDER_NUMBER)
        return self.get_text(self.order_locators.MODAL_ORDER_NUMBER)
    
    @allure.step('Получить реальный номер заказа')
    def get_real_order_number(self):
        initial_number = self.get_text(self.order_locators.MODAL_ORDER_NUMBER)
        
        self.wait_for_counter_change(
            counter_method=lambda: self.get_text(self.order_locators.MODAL_ORDER_NUMBER),
            initial_value=initial_number,
            timeout=15
        )
        
        real_number = self.get_text(self.order_locators.MODAL_ORDER_NUMBER)
        print(f"Реальный номер заказа: {real_number}")
        return real_number
    
    @allure.step('Закрыть окно заказа')
    def close_order_modal(self):
        self.wait_until_clickable(self.order_locators.MODAL_ORDER_CLOSE)
        self.click_with_js(self.order_locators.MODAL_ORDER_CLOSE)
        self.wait_until_hidden(self.order_locators.MODAL_ORDER_OVERLAY)
    
    # --- Навигация ---
    @allure.step('Перейти в ленту заказов через JavaScript')
    def go_to_feed_with_js(self):
        self.wait_until_clickable(self.locators.NAV_ORDERS_FEED)
        self.click_with_js(self.locators.NAV_ORDERS_FEED)
        self.wait_until_visible(self.locators.ORDERS_FEED_HEADING)
    
    @allure.step('Перейти в конструктор')
    def go_to_constructor_section(self):
        self.wait_until_clickable(self.locators.NAV_CONSTRUCTOR)
        self.click_element(self.locators.NAV_CONSTRUCTOR)
        
    @allure.step('Перейти в ленту заказов')
    def go_to_feed_section(self):
        self.wait_until_hidden(self.order_locators.MODAL_ORDER_OVERLAY)
        self.wait_until_clickable(self.locators.NAV_ORDERS_FEED)
        self.click_element(self.locators.NAV_ORDERS_FEED)
        self.wait_until_visible(self.locators.ORDERS_FEED_HEADING)
    
    # --- Получение статистики ---
    @allure.step('Получить счетчик выполненных заказов')
    def get_completed_orders_count(self):
        return self.get_text(self.order_locators.STATS_TOTAL_ORDERS)
    
    @allure.step('Получить счетчик заказов за сегодня')
    def get_today_orders_count(self):
        return self.get_text(self.order_locators.STATS_TODAY_ORDERS)
    
    @allure.step('Получить номера заказов в работе')
    def get_orders_in_progress(self):
        self.wait_until_visible(self.order_locators.ORDER_NUMBERS_IN_PROGRESS)
        return self.get_text(self.order_locators.ORDER_NUMBERS_IN_PROGRESS)