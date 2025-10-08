from selenium.webdriver.common.by import By


class KinopoiskLocators:
    # Локаторы для поиска
    SEARCH_INPUT = (By.NAME, "kp_query")
    SEARCH_RESULTS = (By.CLASS_NAME, "search_results")

    # Локаторы для фильма
    MOVIE_LINK = (By.LINK_TEXT, "Форрест Гамп")
    MOVIE_RATING = (By.CLASS_NAME, "styles_ratingKpTop__8p7mM")

    # Локаторы для наград
    AWARDS_BUTTON = (By.CLASS_NAME, "styles_img__tzB_Q")
    AWARDS_TITLE = (By.CLASS_NAME, "breadcrumbs__link")
