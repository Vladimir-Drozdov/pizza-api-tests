import allure

from data.order_data import UNKNOWN_ID


@allure.feature("Получение заказов")
@allure.title("GET /orders/{id} возвращает тот же заказ")
def test_get_order(client, order):
    response = client.get_order(order["id"])
    assert response.status_code == 200
    assert response.json() == order


@allure.feature("Получение заказов")
@allure.title("GET /orders возвращает список, в нём есть наш заказ")
def test_list_orders(client, order):
    response = client.list_orders()
    assert response.status_code == 200

    orders = response.json()
    assert isinstance(orders, list)
    found = [o for o in orders if o["id"] == order["id"]]
    assert len(found) == 1
    for field in ["id", "status", "totalAmount", "currency", "deliveryZone"]:
        assert field in found[0]


@allure.feature("Получение заказов")
@allure.title("Несуществующий заказ - 404")
def test_get_unknown_order(client):
    response = client.get_order(UNKNOWN_ID)
    assert response.status_code == 404
    assert response.json()["status"] == 404


@allure.feature("Получение заказов")
@allure.title("Некорректный id - 400")
def test_get_order_bad_id(client):
    response = client.get_order("not-a-uuid")
    assert response.status_code == 400