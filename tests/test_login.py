import pytest
import allure
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from pages.login_page import LoginPage


@pytest.fixture(scope="function")
def driver():
    chrome_options = Options()
    chrome_options.add_argument("--headless=new")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--window-size=1920,1080")
    chrome_options.add_argument("--disable-blink-features=AutomationControlled")

    driver = webdriver.Chrome(options=chrome_options)
    driver.implicitly_wait(5)
    
    yield driver
    
    driver.quit()


@allure.feature("Авторизация")
@allure.story("Тесты логина на Sauce Demo")
class TestLogin:
    @allure.title("Успешный логин с валидными данными")
    @allure.description("Проверка успешной авторизации пользователя standard_user")
    def test_successful_login(self, driver):
        login_page = LoginPage(driver)
        
        with allure.step("Открыть страницу логина"):
            login_page.open()
        
        with allure.step("Ввести валидные учетные данные"):
            login_page.login("standard_user", "secret_sauce")
        
        with allure.step("Проверить, что произошел переход на страницу товаров"):
            assert "inventory" in login_page.get_current_url(), \
                "URL должен содержать 'inventory' после успешного логина"
        
        with allure.step("Проверить отображение контейнера с товарами"):
            assert login_page.is_inventory_page_displayed(), \
                "Контейнер с товарами должен отображаться после успешного логина"
    
    @allure.title("Логин с неверным паролем")
    @allure.description("Проверка обработки ошибки при вводе неверного пароля")
    def test_login_with_wrong_password(self, driver):
        login_page = LoginPage(driver)
        
        with allure.step("Открыть страницу логина"):
            login_page.open()
        
        with allure.step("Ввести валидный username и неверный пароль"):
            login_page.login("standard_user", "wrong_password")
        
        with allure.step("Проверить, что остались на странице логина"):
            assert login_page.is_on_login_page(), \
                "Должны остаться на странице логина при ошибке"
        
        with allure.step("Проверить отображение сообщения об ошибке"):
            assert login_page.is_error_message_displayed(), \
                "Сообщение об ошибке должно отображаться"
        
        with allure.step("Проверить текст сообщения об ошибке"):
            error_text = login_page.get_error_message_text()
            assert "Epic sadface" in error_text or "Username and password do not match" in error_text, \
                f"Текст ошибки должен содержать информацию о неверных данных. Получено: {error_text}"
    
    @allure.title("Логин заблокированного пользователя")
    @allure.description("Проверка обработки попытки входа заблокированным пользователем")
    def test_login_locked_out_user(self, driver):
        login_page = LoginPage(driver)
        
        with allure.step("Открыть страницу логина"):
            login_page.open()
        
        with allure.step("Ввести учетные данные заблокированного пользователя"):
            login_page.login("locked_out_user", "secret_sauce")
        
        with allure.step("Проверить, что остались на странице логина"):
            assert login_page.is_on_login_page(), \
                "Должны остаться на странице логина для заблокированного пользователя"
        
        with allure.step("Проверить отображение сообщения об ошибке"):
            assert login_page.is_error_message_displayed(), \
                "Сообщение об ошибке должно отображаться для заблокированного пользователя"
        
        with allure.step("Проверить текст сообщения об ошибке"):
            error_text = login_page.get_error_message_text()
            assert "locked out" in error_text.lower(), \
                f"Текст ошибки должен содержать информацию о блокировке. Получено: {error_text}"
    
    @allure.title("Логин с пустыми полями")
    @allure.description("Проверка обработки попытки входа без ввода данных")
    def test_login_with_empty_fields(self, driver):
        login_page = LoginPage(driver)
        
        with allure.step("Открыть страницу логина"):
            login_page.open()
        
        with allure.step("Попытаться войти без ввода данных"):
            login_page.click_login_button()
        
        with allure.step("Проверить, что остались на странице логина"):
            assert login_page.is_on_login_page(), \
                "Должны остаться на странице логина при пустых полях"
        
        with allure.step("Проверить отображение сообщения об ошибке"):
            assert login_page.is_error_message_displayed(), \
                "Сообщение об ошибке должно отображаться при пустых полях"
        
        with allure.step("Проверить текст сообщения об ошибке"):
            error_text = login_page.get_error_message_text()
            assert "required" in error_text.lower() or "Username is required" in error_text, \
                f"Текст ошибки должен указывать на обязательность заполнения полей. Получено: {error_text}"
    
    @allure.title("Логин пользователем performance_glitch_user")
    @allure.description("Проверка корректного перехода и открытия страницы despite возможных задержек")
    def test_login_performance_glitch_user(self, driver):
        login_page = LoginPage(driver)
        
        with allure.step("Открыть страницу логина"):
            login_page.open()
        
        with allure.step("Ввести учетные данные performance_glitch_user"):
            login_page.login("performance_glitch_user", "secret_sauce")
        
        with allure.step("Проверить, что произошел переход на страницу товаров (с учетом возможных задержек)"):
            from selenium.webdriver.support.ui import WebDriverWait
            wait = WebDriverWait(driver, 30)
            wait.until(
                lambda d: "inventory" in d.current_url
            )
            assert "inventory" in login_page.get_current_url(), \
                "URL должен содержать 'inventory' после успешного логина performance_glitch_user"
        with allure.step("Проверить отображение контейнера с товарами"):
            assert login_page.is_inventory_page_displayed(), \
                "Контейнер с товарами должен отображаться после успешного логина performance_glitch_user"

