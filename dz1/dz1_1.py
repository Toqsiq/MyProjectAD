def calculate_delivery_price(distance):
    return 150 + 70 * distance


if __name__ == "__main__":
    user_dist = float(input("Введите длину пути в км: "))
    delivery_price = calculate_delivery_price(user_dist)
    print("Цена доставки:", delivery_price, "руб.")