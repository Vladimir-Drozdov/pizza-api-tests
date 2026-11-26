import allure
import pytest

from data.order_data import make_order

FIELDS = ["id", "address", "items", "status", "totalAmount",
          "currency", "deliveryZone", "cancellationReason"]


@allure.feature("Создание заказа")
@allure.title("Заказ создаётся, возвращается 201 и корректное тело")
def test_create_order_ok(client):
    body = make_order()
    response = client.create_order(body)
    assert response.status_code == 201

    data = response.json()
    for field in FIELDS:
        assert field in data

    assert isinstance(data["id"], str)
    assert isinstance(data["items"], list)
    assert data["status"] == "CREATED"
    assert data["address"] == body["address"]
    assert data["items"] == body["items"]
    assert float(data["totalAmount"]) == 24.0
    assert data["currency"] == "EUR"
    assert data["deliveryZone"] == "OUTSKIRTS"
    assert data["cancellationReason"] is None
    assert response.headers["Location"].endswith("/orders/" + data["id"])


@allure.feature("Создание заказа")
@allure.title("Цена двух больших пицц = 24 EUR")
def test_total_price(client):
    data = client.create_order(make_order()).json()
    assert float(data["totalAmount"]) == 24.0
    assert data["currency"] == "EUR"


@allure.feature("Создание заказа")
@allure.title("Созданный заказ можно получить по id")
def test_created_order_can_be_found(client):
    created = client.create_order(make_order()).json()
    response = client.get_order(created["id"])
    assert response.status_code == 200
    assert response.json()["id"] == created["id"]


@allure.feature("Создание заказа")
@allure.title("Пустой список пицц - 400")
def test_empty_items(client):
    response = client.create_order(make_order(items=[]))
    assert response.status_code == 400


@allure.feature("Создание заказа")
@allure.title("Нет адреса - 400")
def test_no_address(client):
    body = make_order()
    del body["address"]
    response = client.create_order(body)
    assert response.status_code == 400


@allure.feature("Создание заказа")
@allure.title("Пустое поле адреса {field} - 400")
@pytest.mark.parametrize("field", ["city", "street", "house", "postcode"])
def test_empty_address_field(client, field):
    body = make_order()
    body["address"][field] = ""
    response = client.create_order(body)
    assert response.status_code == 400
    assert response.json()["status"] == 400


@allure.feature("Создание заказа")
@allure.title("Неизвестный размер пиццы - 400")
def test_wrong_size(client):
    items = [{"name": "Margherita", "size": "HUGE", "qty": 1}]
    response = client.create_order(make_order(items=items))
    assert response.status_code == 400


@allure.feature("Создание заказа")
@allure.title("Количество {qty} - 400")
@pytest.mark.parametrize("qty", [0, -1])
def test_wrong_qty(client, qty):
    items = [{"name": "Margherita", "size": "SMALL", "qty": qty}]
    response = client.create_order(make_order(items=items))
    assert response.status_code == 400


@allure.feature("Создание заказа")
@allure.title("Пустое название пиццы - 400")
def test_empty_pizza_name(client):
    items = [{"name": " ", "size": "SMALL", "qty": 1}]
    response = client.create_order(make_order(items=items))
    assert response.status_code == 400