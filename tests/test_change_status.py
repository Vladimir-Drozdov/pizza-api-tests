import allure
import pytest

from data.order_data import UNKNOWN_ID

STATUSES = ["PAID", "COOKING", "OUT_FOR_DELIVERY", "DELIVERED"]


@allure.feature("Смена статуса")
@allure.title("CREATED -> PAID")
def test_created_to_paid(client, order):
    response = client.change_status(order["id"], "PAID")
    assert response.status_code == 200
    assert response.json()["status"] == "PAID"


@allure.feature("Смена статуса")
@allure.title("Весь путь заказа до DELIVERED")
def test_all_statuses(client, order):
    for status in STATUSES:
        response = client.change_status(order["id"], status)
        assert response.status_code == 200
        assert response.json()["status"] == status

    assert client.get_order(order["id"]).json()["status"] == "DELIVERED"


@allure.feature("Смена статуса")
@allure.title("Нельзя сразу перейти из CREATED в {status} - 409")
@pytest.mark.parametrize("status", ["COOKING", "OUT_FOR_DELIVERY", "DELIVERED"])
def test_wrong_transition(client, order, status):
    response = client.change_status(order["id"], status)
    assert response.status_code == 409
    assert client.get_order(order["id"]).json()["status"] == "CREATED"


@allure.feature("Смена статуса")
@allure.title("Неизвестный статус - 400")
def test_unknown_status(client, order):
    response = client.change_status(order["id"], "FLYING")
    assert response.status_code == 400


@allure.feature("Смена статуса")
@allure.title("Пустой статус - 400")
def test_empty_status(client, order):
    response = client.change_status(order["id"], "")
    assert response.status_code == 400


@allure.feature("Смена статуса")
@allure.title("Заказа нет - 404")
def test_status_unknown_order(client):
    response = client.change_status(UNKNOWN_ID, "PAID")
    assert response.status_code == 404


@allure.feature("Смена статуса")
@allure.title("Некорректный id - 400")
def test_status_bad_id(client):
    response = client.change_status("not-a-uuid", "PAID")
    assert response.status_code == 400