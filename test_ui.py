import pytest
import allure
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support import expected_conditions as EC
from kinopoisk_page import KinopoiskPage
from locators import KinopoiskLocators


@pytest.fixture
def driver():
    """
    Фикстура для инициализации и завершения работы драйвера.
    """
    driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
    driver.maximize_window()
    yield driver
    driver.quit()


@allure.severity(allure.severity_level.CRITICAL)
@allure.feature("UI Tests")
class TestKinopoisk:

    @allure.title("Тест поиска фильма")
    @pytest.mark.ui
    def test_movie_search(self, driver):
        kinopoisk = KinopoiskPage(driver)

        with allure.step("Открытие главной страницы"):
            kinopoisk.open_main_page()

        with allure.step("Поиск фильма"):
            kinopoisk.moovie_search("Форрест Гамп")
            with allure.step("Проверка результатов"):
                results = kinopoisk.wait.until(
                    EC.presence_of_element_located(KinopoiskLocators.SEARCH_RESULTS))
                assert "Форрест Гамп" in results.text

    @allure.title("Тест проверки рейтинга фильма")
    @pytest.mark.ui
    def test_movie_rating(self, driver):
        kinopoisk = KinopoiskPage(driver)

        with allure.step("Открытие главной страницы"):
            kinopoisk.open_main_page()

        with allure.step("Поиск фильма"):
            kinopoisk.moovie_search("Форрест Гамп")

        with allure.step("Переход на страницу фильма"):
            kinopoisk.moovie_selection()

        with allure.step("Проверка рейтинга"):
            kinopoisk.movie_rating()

    @allure.title("Тест раздела наград")
    @pytest.mark.ui
    def test_movie_awards(self, driver):
        kinopoisk = KinopoiskPage(driver)

        with allure.step("Открытие главной страницы"):
            kinopoisk.open_main_page()

        with allure.step("Поиск фильма"):
            kinopoisk.moovie_search("Форрест Гамп")

        with allure.step("Переход на страницу фильма"):
            kinopoisk.moovie_selection()

        with allure.step("Проверка раздела наград"):
            kinopoisk.open_awards()

    @allure.title("Тест навигации по сайту")
    @pytest.mark.ui
    def test_navigation(self, driver):
        kinopoisk = KinopoiskPage(driver)

        with allure.step("Открытие главной страницы"):
            kinopoisk.open_main_page()

        with allure.step("Проверка заголовка страницы"):
            assert "Кинопоиск" in driver.title

    @allure.title("Тест функциональности поиска")
    @pytest.mark.ui
    def test_search_functionality(self, driver):
        kinopoisk = KinopoiskPage(driver)

        with allure.step("Открытие главной страницы"):
            kinopoisk.open_main_page()

        with allure.step("Поиск фильма"):
            kinopoisk.moovie_search("Форрест Гамп")

        with allure.step("Проверка отображения результатов"):
            results = kinopoisk.wait.until(
                EC.presence_of_element_located(KinopoiskLocators.SEARCH_RESULTS))
            assert "Форрест Гамп" in results.text
