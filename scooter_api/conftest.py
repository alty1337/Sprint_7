import pytest

from helpers import delete_courier, get_courier_data, get_courier_id_from_login, send_create_courier_request


@pytest.fixture
def registered_courier():
    payload = get_courier_data()
    send_create_courier_request(payload)

    yield payload

    courier_id = get_courier_id_from_login(payload["login"], payload["password"])
    if courier_id is not None:
        delete_courier(courier_id)
