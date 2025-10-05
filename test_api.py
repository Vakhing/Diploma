import requests
import pytest
import allure

base_url: (str) = 'https://kinopoiskapiunofficial.tech'


@allure.severity(allure.severity_level.CRITICAL)
@allure.feature("API Tests")
class TestKinopoiskAPI:

    my_headers = {
        'X-API-KEY': '7b53583d-1312-4e81-8b0c-541a049f20cd',
        'Content-Type': 'application/json'
    }

    my_params = {
        'order': 'YEAR', 'type': 'ALL',
        'ratingFrom': '7', 'ratingTo': '10',
        'yearFrom': '1999', 'yearTo': '2005',
        'page': '1',
    }

    @allure.feature('Позитивные проверки')
    @allure.title('Поиск фильма по году и рейтингу')
    @pytest.mark.api
    def test_search_moovie_year_rate(self):
        with allure.step("Даем запрос на поиск фильма"):
            resp = requests.get(base_url + '/api/v2.2/films', headers=self.my_headers, params=self.my_params)
        with allure.step("Проверка об успешном запросе. Статус код 200"):
            assert resp.status_code == 200

    @allure.title('Поиск актера по имени')
    @pytest.mark.api
    def test_search_achtor_name(self):
        name_param = {'name': 'ДжонниДепп', 'page': '1'}
        with allure.step("Даем запрос на поиск актера по имени"):
            resp = requests.get(base_url + '/api/v1/persons', headers=self.my_headers, params=name_param)
        with allure.step("Проверка об успешном запросе. Статус код 200"):
            response_body = resp.json()
            assert resp.status_code == 200
            assert response_body['items'][0]['nameEn'] == "Johnny Depp"

    @allure.title('Поиск информации о наградах фильма')
    @pytest.mark.api
    def test_get_awards_info(self):
        film_id = 312
        with allure.step("Даем запрос на поиск информации о наградах фильма"):
            resp = requests.get(base_url + f'/api/v2.2/films/{film_id}/awards', headers=self.my_headers)
        with allure.step("Проверка об успешном запросе. Статус код 200"):
            response_body = resp.json()
            assert resp.status_code == 200
            assert len(response_body['items'][0]) > 5
            assert response_body['items'][2]['nominationName'] == "Лучший фильм"

    @allure.title('Поиск фильма по ключевому названию')
    @allure.feature('Негативные проверки')
    @pytest.mark.api
    def test_search_by_keyword(self):
        with allure.step("Даем запрос на поиск фильма по ключевому названию"):
            resp = requests.get(base_url + '/api/v2.1/films/search-by-keyword', headers=self.my_headers)
        with allure.step("Bad request. Статус код 400"):
            response_body = resp.json()
            assert resp.status_code == 400
            assert "is not present" in response_body['message']

    @allure.title('Нет авторизации. Ошибка 401')
    @pytest.mark.api
    def test_bad_auth(self):
        film_id = 312
        bad_headers = {}
        with allure.step("Даем запрос на поиск фильма без ключа авторизации"):
            resp = requests.get(base_url + f'/api/v2.2/films/{film_id}', headers=bad_headers)
        with allure.step("Unauthorized. Статус код 401"):
            response_body = resp.json()
            assert resp.status_code == 401
            assert "You don't have permissions." in response_body['message']
