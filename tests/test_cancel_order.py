import allure

from data.order_data import UNKNOWN_ID

REASON = "Ошибочный заказ"


@allure.feature("Отмена заказа")
@allure.title("Отмена заказа - 204, статус CANCELLED, причина сохранилась")
def test_cancel_order(client, order):
    response = client.cancel_order(order["id"], REASON)
    assert response.status_code == 204

    data = client.get_order(order["id"]).json()
    assert data["status"] == "CANCELLED"
    assert data["cancellationReason"] == REASON


@allure.feature("Отмена заказа")
@allure.title("Повторная отмена с той же причиной - 204")
def test_cancel_twice_same_reason(client, order):
    client.cancel_order(order["id"], REASON)
    response = client.cancel_order(order["id"], REASON)
    assert response.status_code == 204


@allure.feature("Отмена заказа")
@allure.title("Повторная отмена с другой причиной - 409")
def test_cancel_twice_other_reason(client, order):
    client.cancel_order(order["id"], REASON)
    response = client.cancel_order(order["id"], "Другая причина")
    assert response.status_code == 409


@allure.feature("Отмена заказа")
@allure.title("Доставленный заказ отменить нельзя - 409")
def test_cancel_delivered(client, order):
    for status in ["PAID", "COOKING", "OUT_FOR_DELIVERY", "DELIVERED"]:
        client.change_status(order["id"], status)
    response = client.cancel_order(order["id"], REASON)
    assert response.status_code == 409


@allure.feature("Отмена заказа")
@allure.title("Без причины - 400")
def test_cancel_without_reason(client, order):
    response = client.cancel_order(order["id"])
    assert response.status_code == 400


@allure.feature("Отмена заказа")
@allure.title("Причина длиннее 1000 символов - 400")
def test_cancel_long_reason(client, order):
    response = client.cancel_order(order["id"], "a" * 1001)
    assert response.status_code == 400


@allure.feature("Отмена заказа")
@allure.title("Заказа нет - 404")
def test_cancel_unknown_order(client):
    response = client.cancel_order(UNKNOWN_ID, REASON)
    assert response.status_code == 404


@allure.feature("Отмена заказа")
@allure.title("Некорректный id - 400")
def test_cancel_bad_id(client):
    response = client.cancel_order("not-a-uuid", REASON)
    assert response.status_code == 400