import pytest
import allure

from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By


@pytest.fixture
def driver():
    """
    Фикстура для инициализации и завершения работы драйвера.
    """
    driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
    driver.maximize_window()
    yield driver
    driver.quit()


class Kinopoisk:
    """
    Класс, описывающий действия в веб-сервисе "Кинопоиск"
    """
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 4)

    def open_main_page(self):
        self.driver.get("https://www.kinopoisk.ru/")
        assert "Кинопоиск" in self.driver.title

    def moovie_search(self, moovie_name):

        input = self.driver.find_element(By.NAME, "kp_query")
        input.send_keys(moovie_name)
        input = self.wait.until(EC.element_to_be_clickable((By.NAME, "kp_query")))
        input.submit()

    def moovie_selection(self):
        film = self.driver.find_element(By.LINK_TEXT, "Форрест Гамп")
        film.click()

    def movie_rating(self):
        rating = self.driver.find_element(By.CLASS_NAME, "styles_ratingKpTop__8p7mM")
        assert float(rating.text) > 8.0

    def open_awards(self):
        awards = self.driver.find_element(By. CLASS_NAME, "styles_img__tzB_Q")
        awards.click()
        self.wait.until(
            EC.presence_of_element_located((By.CLASS_NAME, "breadcrumbs__link")))
        # assert "Награды" in rewards.text
        awards_title = self.driver.find_element(By.CLASS_NAME, "breadcrumbs__link")
        assert "Награды" in awards_title.text


@allure.severity(allure.severity_level.CRITICAL)
@allure.feature("UI Tests")
class TestKinopoisk:

    @allure.title("Тест поиска фильма")
    def test_movie_search(self, driver):
        kinopoisk = Kinopoisk(driver)

        with allure.step("Открытие главной страницы"):
            kinopoisk.open_main_page()

        with allure.step("Поиск фильма"):
            kinopoisk.moovie_search("Форрест Гамп")
            with allure.step("Проверка результатов"):
                results = kinopoisk.wait.until(
                    EC.presence_of_element_located((By.CLASS_NAME, "search_results")))
                assert "Форрест Гамп" in results.text

        with allure.step("Выбор подходящего фильма"):
            kinopoisk.moovie_selection()

        with allure.step("Чтение рейтинга"):
            kinopoisk.movie_rating()

        with allure.step("Открытие раздела 'Награды'"):
            kinopoisk.open_awards()
