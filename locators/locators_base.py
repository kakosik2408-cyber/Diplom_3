from selenium.webdriver.common.by import By

class BaseLocators:
    """Базовые локаторы для элементов интерфейса"""
    
    # Элементы главной страницы
    MAIN_LOGIN_BUTTON = (By.XPATH, "//button[contains(., 'Войти в аккаунт')]")
    CONSTRUCTOR_ELEMENT = (By.XPATH, '//img[@alt="Флюоресцентная булка R2-D3"]')
    BURGER_CONSTRUCTOR_AREA = (By.XPATH, "//ul[contains(@class, 'BurgerConstructor_basket__list__l9dp_')]")
    CREATE_ORDER_BUTTON = (By.XPATH, "//button[contains(., 'Оформить заказ')]")
    
    # Навигация
    HEADER_LOGO = (By.XPATH, "//div[@class='AppHeader_header__logo__2D0X2']")
    NAV_CONSTRUCTOR = (By.XPATH, "//p[text()='Конструктор']")
    NAV_ORDERS_FEED = (By.XPATH, "//p[text()='Лента Заказов']")
    NAV_PERSONAL_ACCOUNT = (By.XPATH, "//a[contains(@class, 'AppHeader_header__link')]")
    
    # Форма авторизации
    LOGIN_EMAIL_FIELD = (By.XPATH, "//input[@type='text']")
    LOGIN_PASSWORD_FIELD = (By.XPATH, "//input[@type='password']")
    LOGIN_SUBMIT_BUTTON = (By.XPATH, "//button[contains(., 'Войти')]")
    
    # Ингредиенты
    INGREDIENT_FLUORESCENT_BUN = (By.XPATH, "//img[contains(@alt, 'Флюоресцентная булка R2-D3')]")
    INGREDIENT_SAUCE = (By.XPATH, "//img[contains(@alt, 'Соус с шипами Антарианского плоскоходца')]")
    SAUCE_COUNTER = (By.XPATH, "//p[text()='Соус с шипами Антарианского плоскоходца']/ancestor::a//p[contains(@class, 'counter_counter__num')]")
    
    # Лента заказов
    ORDERS_FEED_HEADING = (By.XPATH, "//h1[@class='text text_type_main-large mt-10 mb-5' and text()='Лента заказов']")
    
    # Модальные окна
    MODAL_WINDOW = (By.XPATH, "//div[contains(@class, 'Modal_modal')]")
    MODAL_CLOSE = (By.XPATH, '//button[contains(@class, "Modal_modal__close")]')