# задание 1.1
def calculate_delivery_price(distance):
    price = 150 + 70 * distance
    return price


# задание 1.2
def calculate_premium(sales, plan):
    if sales > plan:
        premium = (sales - plan) * 0.10
    else:
        premium = 0
    return premium


# задание 1.3
def calculate_deposit_profit(deposit_sum):
    profit = deposit_sum * 0.10 * 1.5
    return profit


# задание 2.1
def calculate_shop_total(name, unit_price, quantity, is_action):

    total = unit_price * quantity

    if quantity >= 5:
        total = total - (total * 0.10)

    if is_action == "да":
        total = total - (total * 0.15)

    return round(total, 2)


# задание 2.2
def choose_restaurant_table(guests):
    if guests <= 2:
        return "Маленький стол"
    elif guests <= 4:
        return "Средний стол"
    elif guests <= 8:
        return "Большой стол"
    else:
        return "Компания более 8-и человек ресторан разместить не сможет"


# задание 2.3
def check_client_discount(name, age, orders_count, total_spent):

    if age > 60:
        return "Клиент " + name + " получает скидку"

    elif orders_count >= 4 and total_spent > 5000:
        return "Клиент " + name + " получает скидку"

    else:
        return "Клиент " + name + " не получает скидку"


# задание 2.4
def check_parcel_size(weight, length, width, height):

    dimensions_sum = length + width + height

    if weight <= 5 and dimensions_sum < 100:
        return "Малогабаритное отправление"
    else:
        return "Обычное отправление"


# задание 4.1
def find_highest_rating(ratings_list):

    highest = ratings_list[0]

    for num in ratings_list:
        if num > highest:
            highest = num

    return highest


# задание 4.2
def calculate_retail_prices(wholesale_list):

    retail_list = []

    for price in wholesale_list:

        new_price = price * 1.18

        new_price = round(new_price, 2)

        retail_list.append(new_price)

    return retail_list


# задание 4.3
def count_failed_employees(sales_list, plan_value):
    failed_count = 0
    for s in sales_list:
        if s < plan_value:
            failed_count = failed_count + 1
    return failed_count


# задание 4.4
def remove_guest_duplicates(dirty_list):

    clean_list = []

    for name in dirty_list:

        if name not in clean_list:

            clean_list.append(name)

    return clean_list
