from dz2 import choose_restaurant_table


def test_restaurant_table():
    table = choose_restaurant_table(3)
    assert table == "Средний стол"
