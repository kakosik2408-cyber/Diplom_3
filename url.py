class Urls:
    # Базовый URL приложения
    BASE_URL = "https://stellarburgers.education-services.ru"
    
    # Веб-страницы 
    MAIN_PAGE = BASE_URL + "/"
    LOGIN_PAGE = BASE_URL + "/login"
    ORDERS_FEED = BASE_URL + "/feed"
    PROFILE_PAGE = BASE_URL + "/profile"
    REGISTER_PAGE = BASE_URL + "/register"
    
    # API эндпоинты 
    CREATE_USER_API = BASE_URL + "/api/auth/register"
    LOGIN_API = BASE_URL + "/api/auth/login"