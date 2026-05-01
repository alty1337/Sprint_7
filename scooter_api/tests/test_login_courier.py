import allure
import pytest

from data import COURIER_NOT_FOUND_MESSAGE, NOT_ENOUGH_LOGIN_DATA_MESSAGE
from helpers import get_courier_data, send_login_courier_request


class TestLoginCourier:
    @allure.title("Курьер может авторизоваться")
    @allure.description("Проверяем успешный логин курьера")
    def test_courier_can_login(self, registered_courier):
        login_request_data = {
            "login": registered_courier["login"],
            "password": registered_courier["password"],
        }

        response = send_login_courier_request(login_request_data)

        assert response.status_code == 200
        assert "id" in response.json()

    @allure.title("Нельзя авторизоваться без обязательного поля")
    @allure.description("Проверяем ошибку, если не передать логин или пароль")
    @pytest.mark.parametrize("missing_field", ["login", "password"])
    def test_cannot_login_without_required_field(self, registered_courier, missing_field):
        login_request_data = {
            "login": registered_courier["login"],
            "password": registered_courier["password"],
        }

        if missing_field == "login":
            del login_request_data["login"]
        else:
            login_request_data["password"] = ""

        response = send_login_courier_request(login_request_data)

        assert response.status_code == 400
        assert response.json()["message"] == NOT_ENOUGH_LOGIN_DATA_MESSAGE

    @allure.title("Система возвращает ошибку при неверном логине или пароле")
    @allure.description("Проверяем ошибку авторизации с неверными данными")
    @pytest.mark.parametrize(
        "login_value,password_value",
        [
            ("wrong_login", "correct_password"),
            ("correct_login", "wrong_password"),
        ],
    )
    def test_cannot_login_with_wrong_credentials(
        self, registered_courier, login_value, password_value
    ):
        login_request_data = {
            "login": registered_courier["login"],
            "password": registered_courier["password"],
        }

        if login_value == "wrong_login":
            login_request_data["login"] = "wronglogin"

        if password_value == "wrong_password":
            login_request_data["password"] = "wrongpassword"

        response = send_login_courier_request(login_request_data)

        assert response.status_code == 404
        assert response.json()["message"] == COURIER_NOT_FOUND_MESSAGE

    @allure.title("Нельзя авторизоваться под несуществующим пользователем")
    @allure.description("Проверяем ошибку логина для несуществующего курьера")
    def test_cannot_login_nonexistent_courier(self):
        courier_data = get_courier_data()
        login_request_data = {
            "login": courier_data["login"],
            "password": courier_data["password"],
        }

        response = send_login_courier_request(login_request_data)

        assert response.status_code == 404
        assert response.json()["message"] == COURIER_NOT_FOUND_MESSAGE
