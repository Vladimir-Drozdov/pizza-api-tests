import pytest

from clients.orders_client import OrdersClient
from data.order_data import make_order


@pytest.fixture(scope="session")
def client():
    return OrdersClient()


@pytest.fixture
def order(client):
    response = client.create_order(make_order())
    assert response.status_code == 201
    return response.json()