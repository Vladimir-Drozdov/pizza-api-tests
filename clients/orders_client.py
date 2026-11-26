import requests

from config.settings import BASE_URL, TIMEOUT


class OrdersClient:

    def __init__(self):
        self.url = BASE_URL + "/orders"

    def create_order(self, body):
        return requests.post(self.url, json=body, timeout=TIMEOUT)

    def get_order(self, order_id):
        return requests.get(f"{self.url}/{order_id}", timeout=TIMEOUT)

    def list_orders(self):
        return requests.get(self.url, timeout=TIMEOUT)

    def change_status(self, order_id, status):
        return requests.patch(f"{self.url}/{order_id}/status",
                              json={"status": status}, timeout=TIMEOUT)

    def cancel_order(self, order_id, reason=None):
        params = {}
        if reason is not None:
            params["reason"] = reason
        return requests.delete(f"{self.url}/{order_id}", params=params, timeout=TIMEOUT)