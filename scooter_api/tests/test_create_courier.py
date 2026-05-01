import allure
import pytest

from data import COURIER_EXISTS_MESSAGE, NOT_ENOUGH_DATA_MESSAGE
from helpers import delete_courier, get_courier_data, get_courier_id_from_login, send_create_courier_request


class TestCreateCourier:
    @allure.title("Курьера можно создать")
    @allure.description("Проверяем успешное создание нового курьера")
    def test_create_courier_success(self):
        courier_data = get_courier_data()

        response = send_create_courier_request(courier_data)

        courier_id = get_courier_id_from_login(
            courier_data["login"], courier_data["password"]
        )
        if courier_id is not None:
            delete_courier(courier_id)

        assert response.status_code == 201
        assert response.json() == {"ok": True}

    @allure.title("Нельзя создать двух одинаковых курьеров")
    @allure.description("Проверяем ошибку при повторном создании курьера с тем же логином")
    def test_cannot_create_duplicate_courier(self):
        courier_data = get_courier_data()
        send_create_courier_request(courier_data)

        response = send_create_courier_request(courier_data)

        courier_id = get_courier_id_from_login(
            courier_data["login"], courier_data["password"]
        )
        if courier_id is not None:
            delete_courier(courier_id)

        assert response.status_code == 409
        assert response.json()["message"] == COURIER_EXISTS_MESSAGE

    @allure.title("Нельзя создать курьера без обязательного поля")
    @allure.description("Проверяем ошибку, если не передать логин или пароль")
    @pytest.mark.parametrize("missing_field", ["login", "password"])
    def test_cannot_create_courier_without_required_field(self, missing_field):
        courier_data = get_courier_data()
        del courier_data[missing_field]

        response = send_create_courier_request(courier_data)

        assert response.status_code == 400
        assert response.json()["message"] == NOT_ENOUGH_DATA_MESSAGE
