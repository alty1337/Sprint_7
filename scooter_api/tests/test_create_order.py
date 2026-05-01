import allure
import pytest
import requests

from data import BASE_ORDER_DATA, ORDER_COLOR_DATA
from urls import ORDER_CREATE_URL


class TestCreateOrder:
    @allure.title("Можно создать заказ с разным набором цветов")
    @allure.description("Проверяем создание заказа с BLACK, GREY, двумя цветами и без цвета")
    @pytest.mark.parametrize("test_name,color", ORDER_COLOR_DATA)
    def test_create_order_with_different_colors(self, test_name, color):
        order_data = BASE_ORDER_DATA.copy()

        if color is not None:
            order_data["color"] = color

        response = requests.post(ORDER_CREATE_URL, json=order_data)

        assert response.status_code == 201
        assert "track" in response.json()
