from pages.pages_order import OrderPage
import allure


class TestOrder:
    
    @allure.title('Заказ появляется в разделе "В работе"')
    @allure.description('Номер заказа отображается в разделе "В работе" после оформления')
    def test_order_appears_in_progress(self, authorized_driver):
        with allure.step('Инициализация страницы заказа'):
            order_page = OrderPage(authorized_driver)

        with allure.step('Добавление ингредиентов'):
            order_page.add_ingredients()

        with allure.step('Создание заказа'):
            order_page.create_order()

        with allure.step('Получение реального номера заказа'):
            order_number = order_page.get_real_order_number()

        with allure.step('Закрытие окна подтверждения'):
            order_page.close_order_modal()

        with allure.step('Переход в ленту заказов'):
            order_page.go_to_feed_with_js()

        with allure.step('Получение номера заказа в работе'):
            progress_order_number = order_page.get_orders_in_progress()

        with allure.step('Проверка соответствия номеров'):
            assert order_number in progress_order_number

    @allure.title('Счетчик "Выполнено за всё время" увеличивается')
    @allure.description('Счетчик увеличивается при создании нового заказа')
    def test_total_orders_counter_increases(self, authorized_driver):
        with allure.step('Инициализация страницы заказа'):
            order_page = OrderPage(authorized_driver)

        with allure.step('Переход в ленту заказов'):
            order_page.go_to_feed_section()
    
        with allure.step('Получение начального значения счетчика'):
            initial_count = order_page.get_completed_orders_count()

        with allure.step('Переход в конструктор'):
            order_page.go_to_constructor_section()
    
        with allure.step('Добавление ингредиентов'):
            order_page.add_ingredients()

        with allure.step('Создание заказа'):
            order_page.create_order()

        with allure.step('Закрытие окна подтверждения'):
            order_page.close_order_modal()

        with allure.step('Переход в ленту заказов'):
            order_page.go_to_feed_with_js()

        with allure.step('Проверка увеличения счетчика'):
            updated_count = order_page.get_completed_orders_count()
            assert int(updated_count) == int(initial_count) + 1

    @allure.title('Счетчик "Выполнено за сегодня" увеличивается')
    @allure.description('Счетчик увеличивается при создании нового заказа')
    def test_today_orders_counter_increases(self, authorized_driver):
        with allure.step('Инициализация страницы заказа'):
            order_page = OrderPage(authorized_driver)

        with allure.step('Переход в ленту заказов'):
            order_page.go_to_feed_section()
    
        with allure.step('Получение начального значения счетчика'):
            initial_count = order_page.get_today_orders_count()

        with allure.step('Переход в конструктор'):
            order_page.go_to_constructor_section()
    
        with allure.step('Добавление ингредиентов'):
            order_page.add_ingredients()

        with allure.step('Создание заказа'):
            order_page.create_order()

        with allure.step('Закрытие окна подтверждения'):
            order_page.close_order_modal()

        with allure.step('Переход в ленту заказов'):
            order_page.go_to_feed_with_js()

        with allure.step('Проверка увеличения счетчика'):
            updated_count = order_page.get_today_orders_count()
            assert int(updated_count) == int(initial_count) + 1