from pages.pages_base import BasePage 
import allure
from url import Urls


class MainPage(BasePage):
    
    # --- Навигация по разделам ---
    @allure.step('Перейти в конструктор')
    def navigate_to_constructor(self):
        self.navigate_to(Urls.ORDERS_FEED)
        self.click_element(self.locators.NAV_CONSTRUCTOR)
        self.wait_until_visible(self.locators.INGREDIENT_FLUORESCENT_BUN)

    @allure.step('Перейти в ленту заказов')
    def navigate_to_feed(self):
        self.navigate_to(Urls.MAIN_PAGE)
        self.click_element(self.locators.NAV_ORDERS_FEED)
        self.wait_until_visible(self.locators.ORDERS_FEED_HEADING)
    
    # --- Работа с модальными окнами ---
    @allure.step('Открыть модальное окно ингредиента')
    def open_ingredient_modal(self):
        self.navigate_to(Urls.MAIN_PAGE)
        self.click_element(self.locators.CONSTRUCTOR_ELEMENT)
        self.wait_until_visible(self.locators.MODAL_WINDOW)

    @allure.step('Проверить открытие модального окна')
    def is_modal_displayed(self):
        return self.is_element_displayed(self.locators.MODAL_WINDOW)
    
    @allure.step('Закрыть модальное окно')
    def close_ingredient_modal(self):
        self.click_element(self.locators.MODAL_CLOSE)
        self.wait_until_hidden(self.locators.MODAL_WINDOW)
    
    @allure.step('Проверить закрытие модального окна')
    def is_modal_closed(self):
        return self.is_element_hidden(self.locators.MODAL_WINDOW)
        
    # --- Работа с конструктором ---
    @allure.step('Добавить булку в конструктор')
    def add_bun_to_constructor(self):
        self.drag_ingredient(self.locators.INGREDIENT_FLUORESCENT_BUN, 
                            self.locators.BURGER_CONSTRUCTOR_AREA)

    @allure.step('Добавить соус в конструктор')
    def add_sauce_to_constructor(self):
        self.drag_ingredient(self.locators.INGREDIENT_SAUCE, 
                            self.locators.BURGER_CONSTRUCTOR_AREA)

    @allure.step('Получить значение счетчика соуса')
    def get_sauce_counter_value(self):
        return self.get_text(self.locators.SAUCE_COUNTER)