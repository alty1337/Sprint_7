import allure
import requests

from urls import ORDER_LIST_URL


class TestOrderList:
    @allure.title("В тело ответа возвращается список заказов")
    @allure.description("Проверяем ручку получения списка заказов")
    def test_get_order_list_returns_orders(self):
        response = requests.get(ORDER_LIST_URL)

        assert response.status_code == 200
        assert "orders" in response.json()
        assert isinstance(response.json()["orders"], list)
