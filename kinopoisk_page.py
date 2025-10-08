from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import KinopoiskLocators


class KinopoiskPage:
    """
    Класс, описывающий действия в веб-сервисе "Кинопоиск"
    """
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 6)

    def open_main_page(self):
        self.driver.get("https://www.kinopoisk.ru/")
        assert "Кинопоиск" in self.driver.title

    def moovie_search(self, moovie_name):
        input = self.driver.find_element(*KinopoiskLocators.SEARCH_INPUT)
        input.send_keys(moovie_name)
        input = self.wait.until(EC.element_to_be_clickable(KinopoiskLocators.SEARCH_INPUT))
        input.submit()

    def moovie_selection(self):
        film = self.driver.find_element(*KinopoiskLocators.MOVIE_LINK)
        film.click()

    def movie_rating(self):
        rating = self.driver.find_element(*KinopoiskLocators.MOVIE_RATING)
        assert float(rating.text) > 8.0

    def open_awards(self):
        self.driver.find_element(*KinopoiskLocators.AWARDS_BUTTON).click()
        self.wait.until(
            EC.presence_of_element_located(KinopoiskLocators.AWARDS_TITLE))
        awards_title = self.driver.find_element(*KinopoiskLocators.AWARDS_TITLE)
        assert "Награды" in awards_title.text
