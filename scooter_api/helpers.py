import random
import string

import requests

from urls import COURIER_CREATE_URL, COURIER_LOGIN_URL


def generate_random_string(length):
    letters = string.ascii_lowercase
    random_string = ""
    for _ in range(length):
        random_string = random_string + random.choice(letters)
    return random_string


def get_courier_data():
    login = generate_random_string(10)
    password = generate_random_string(10)
    first_name = generate_random_string(10)

    payload = {
        "login": login,
        "password": password,
        "firstName": first_name,
    }
    return payload


def register_new_courier_and_return_login_password():
    payload = get_courier_data()
    response = requests.post(COURIER_CREATE_URL, data=payload)

    if response.status_code == 201:
        return [payload["login"], payload["password"], payload["firstName"]]

    return []


def send_create_courier_request(payload):
    return requests.post(COURIER_CREATE_URL, data=payload)


def send_login_courier_request(payload):
    return requests.post(COURIER_LOGIN_URL, data=payload)


def get_courier_id_from_login(login, password):
    payload = {
        "login": login,
        "password": password,
    }
    response = send_login_courier_request(payload)
    if response.status_code == 200:
        return response.json()["id"]
    return None


def delete_courier(courier_id):
    return requests.delete(f"{COURIER_CREATE_URL}/{courier_id}")
