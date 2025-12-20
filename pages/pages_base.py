from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from locators.locators_base import BaseLocators 
from selenium.webdriver.common.action_chains import ActionChains
import allure


class BasePage:
    def __init__(self, driver, timeout=30):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)
        self.locators = BaseLocators()
    
    # --- Методы ожидания ---
    @allure.step('Ожидание видимости элемента')
    def wait_until_visible(self, element_locator):
        return self.wait.until(EC.visibility_of_element_located(element_locator))
    
    @allure.step('Ожидание кликабельности элемента')
    def wait_until_clickable(self, element_locator):
        return self.wait.until(EC.element_to_be_clickable(element_locator))
    
    @allure.step('Ожидание скрытия элемента')
    def wait_until_hidden(self, locator):
        return self.wait.until(EC.invisibility_of_element_located(locator))
    
    @allure.step('Ожидание отсутствия элемента')
    def wait_until_absent(self, locator, timeout=10):
        WebDriverWait(self.driver, timeout).until(
            lambda driver: len(driver.find_elements(*locator)) == 0
        )
    
    # --- Основные действия ---
    @allure.step('Открыть страницу')
    def navigate_to(self, url):
        self.driver.get(url)
    
    @allure.step('Кликнуть по элементу')
    def click_element(self, locator):
        element = self.wait_until_clickable(locator)
        element.click()
    
    @allure.step('Кликнуть через JavaScript')
    def click_with_js(self, locator):
        element = self.wait_until_visible(locator)
        self.driver.execute_script("arguments[0].click();", element)
    
    @allure.step('Заполнить поле')
    def enter_text(self, locator, text):
        element = self.wait_until_visible(locator)
        element.clear()
        element.send_keys(text)
    
    @allure.step('Получить текст элемента')
    def get_text(self, locator):
        element = self.wait_until_visible(locator)
        return element.text
    
    # --- Проверки ---
    @allure.step('Проверить отображение элемента')
    def is_element_displayed(self, locator):
        try:
            element = self.wait_until_visible(locator)
            return element.is_displayed()
        except:
            return False
    
    @allure.step('Проверить скрытие элемента')
    def is_element_hidden(self, locator):
        try:
            return not self.is_element_displayed(locator)
        except:
            return True
    
    @allure.step('Получить текущий URL')
    def get_current_url(self):
        return self.driver.current_url
    
    # --- Специальные методы ---
    @allure.step('Перетащить ингредиент')
    def drag_ingredient(self, source_locator, target_locator):
        source = self.wait_until_visible(source_locator)
        target = self.wait_until_visible(target_locator)
        
        actions = ActionChains(self.driver)
        actions.click_and_hold(source).move_to_element(target).release().perform()
        
        self.driver.execute_script("""
        arguments[1].dispatchEvent(new Event('drop', { bubbles: true }));
        """, source, target)
    
    @allure.step('Авторизация пользователя')
    def perform_login(self, email, password):
        """Выполнить авторизацию пользователя"""
        self.click_element(self.locators.MAIN_LOGIN_BUTTON)
        self.wait_until_visible(self.locators.LOGIN_EMAIL_FIELD)
        self.enter_text(self.locators.LOGIN_EMAIL_FIELD, email)
        self.enter_text(self.locators.LOGIN_PASSWORD_FIELD, password)
        self.click_element(self.locators.LOGIN_SUBMIT_BUTTON)
        
        try:
            self.wait_until_visible(self.locators.MAIN_LOGOUT_BUTTON)
        except:
            self.wait_until_hidden(self.locators.MAIN_LOGIN_BUTTON)
            self.wait.until(
                lambda driver: "login" not in driver.current_url.lower()
            )
    
    @allure.step('Авторизация пользователя (алиас)')
    def login_user(self, email, password):
        """Алиас для perform_login"""
        return self.perform_login(email, password)
    
    @allure.step('Ожидание изменения счетчика')
    def wait_for_counter_change(self, counter_method, initial_value, timeout=15):
        return self.wait.until(
            lambda driver: counter_method() != initial_value,
            message=f"Счетчик не изменился от {initial_value}"
        )