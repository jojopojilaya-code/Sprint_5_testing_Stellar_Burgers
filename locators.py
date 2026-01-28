from selenium.webdriver.common.by import By

class MainPageLocators:
    LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти в аккаунт']") 
    PERSONAL_ACCOUNT_LINK = (By.XPATH, "//p[text()='Личный Кабинет']") 

    CONSTRUCTOR_BUTTON = (By.XPATH, "//p[text()='Конструктор']") 
    LOGO_BUTTON = (By.XPATH, "//div[@class='AppHeader_header__logo__2D0X2']") 

class RegistrationLocators:
    NAME_INPUT = (By.XPATH, "//div[label[text()='Имя']]/input") 
    EMAIL_INPUT = (By.XPATH, "//div[label[text()='Email']]/input") 
    PASSWORD_INPUT = (By.XPATH, "//div[label[text()='Пароль']]/input")
    REGISTER_BUTTON = (By.XPATH, "//button[text()='Зарегистрироваться']") 
    ERROR_HINT = (By.XPATH, "//p[text()='Некорректный пароль']") 

class LoginPageLocators:
    EMAIL_INPUT = (By.XPATH, "//label[text()='Email']/../input")
    PASSWORD_INPUT = (By.XPATH, "//label[text()='Пароль']/../input")
    LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти']") 
    REGISTER_LINK = (By.XPATH, "//a[@href='/register']") 
    FORGOT_PASSWORD_LINK = (By.XPATH, "//a[@href='/forgot-password']") 

class RegisterPageLocators:
    LOGIN_LINK = (By.XPATH, "//a[@href='/login']") 

class ProfilePageLocators:
    LOGOUT_BUTTON = (By.XPATH, "//button[text()='Выход']")

class ConstructorPageLocators:
    BUNS_TAB = (By.XPATH, "//span[text()='Булки']")
    SAUCES_TAB = (By.XPATH, "//span[text()='Соусы']")
    FILLINGS_TAB = (By.XPATH, "//span[text()='Начинки']")
    ACTIVE_TAB = (By.XPATH, "//div[contains(@class, 'tab_tab_type_current')]//span")