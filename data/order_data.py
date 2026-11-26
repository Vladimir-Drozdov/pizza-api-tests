import copy

UNKNOWN_ID = "00000000-0000-0000-0000-000000000000"

VALID_ORDER = {
    "address": {
        "city": "London",
        "street": "Damou",
        "house": "1",
        "apartment": "13",
        "postcode": "2012",
    },
    "items": [
        {"name": "Tea", "size": "LARGE", "qty": 2},
    ],
}


def make_order(**changes):
    order = copy.deepcopy(VALID_ORDER)
    order.update(changes)
    return order