from dz1 import calculate_delivery_price


def test_delivery_price():
    price = calculate_delivery_price(5)
    assert price == 500
