def choose_restaurant_table(guests):
    if guests <= 2:
        return "Маленький стол"
    elif guests <= 4:
        return "Средний стол"
    elif guests <= 8:
        return "Большой стол"
    else:
        return "Компания более 8-и человек ресторан разместить не сможет"


if __name__ == "__main__":
    u_guests = int(input("Введите количество гостей: "))
    table_verdict = choose_restaurant_table(u_guests)
    print("Рекомендация ресторана:", table_verdict)