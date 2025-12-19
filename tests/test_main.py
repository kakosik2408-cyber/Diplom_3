from pages.pages_main import MainPage
import allure
from url import Urls

class TestMain:

    @allure.title('Переход по клику на Конструктор')
    @allure.description('Проверка перехода в раздел конструктора')
    def test_navigate_to_constructor(self, driver):
        page = MainPage(driver)
        page.navigate_to_constructor()
        assert page.get_current_url() == Urls.MAIN_PAGE

    @allure.title('Переход по клику на Ленту заказов')
    @allure.description('Проверка перехода в раздел ленты заказов')
    def test_navigate_to_feed(self, driver):
        page = MainPage(driver)
        page.navigate_to_feed()
        assert page.get_current_url() == Urls.ORDERS_FEED

    @allure.title('Открытие модального окна ингредиента')
    @allure.description('При клике на ингредиент открывается модальное окно')
    def test_open_ingredient_modal(self, driver):
        page = MainPage(driver)
        page.open_ingredient_modal()
        assert page.is_modal_displayed()

    @allure.title('Закрытие модального окна ингредиента')
    @allure.description('Модальное окно закрывается по крестику')  
    def test_close_ingredient_modal(self, driver):  
        page = MainPage(driver)
        page.open_ingredient_modal()
        page.close_ingredient_modal()
        assert page.is_modal_closed()  

    @allure.title('Увеличение счетчика ингредиента')
    @allure.description('Счетчик ингредиента увеличивается при добавлении')  
    def test_ingredient_counter_increases(self, driver):  
        page = MainPage(driver)
        page.navigate_to(Urls.MAIN_PAGE)
        
        initial_counter = page.get_sauce_counter_value()
        page.add_bun_to_constructor()
        page.add_sauce_to_constructor()
        
        new_counter = page.get_sauce_counter_value()
        assert new_counter > initial_counter