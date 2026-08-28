import tasks

# задача 1
buyers_input = input("Введите email покупателей:")
real_buyers = buyers_input.split()

subscribers_input = input("Введите email подписчиков:")
real_subscribers = subscribers_input.split()

final_emails = tasks.find_email_intersection(real_buyers, real_subscribers)

print("Этим людям нужно отправить письмо:", final_emails)


# задача 2
order_input = input("Введите заказанные товары:")
real_order = order_input.split()

stock_input = input("Введите товары на складе:")
real_stock = stock_input.split()

missing_products = tasks.find_missing_products(real_order, real_stock)

print("Этих товаров нет на складе:", missing_products)


# задача 3
courier_points = [(1, 2), (3, 4), (1, 10), (5, 5)]

best_point = tasks.find_farthest_point(courier_points)

print("Самая дальняя точка курьера:", best_point)


# задача 4
my_receipt = [("Хлеб", 2, 50), ("Молоко", 1, 90), ("Шоколад", 3, 120)]
final_receipt_sum = tasks.calculate_receipt_total(my_receipt)
print("Общая сумма чека:", final_receipt_sum, "руб.")


# задача 5
user_products = input("Введите проданные товары через пробел: ")
real_products_list = user_products.split()
final_report = tasks.count_product_sales(real_products_list)
print("Колличество продаж:", final_report)


# задача 6
my_deals = [
    ("Иван", 500),
    ("Ольга", 1200),
    ("Иван", 1000),
    ("Петр", 300),
    ("Ольга", 200),
]


best_employee = tasks.find_best_manager(my_deals)

print("Больше всего денег принес менеджер:", best_employee)


# задача 7
hr_data = {"Иван": "IT", "Ольга": "Бухгалтерия", "Мария": "IT", "Петр": "Маркетинг"}


performance_data = [("Иван", 4), ("Ольга", 5), ("Мария", 2), ("Петр", 4)]


report_by_departments = tasks.calculate_department_scores(hr_data, performance_data)

print("Средние оценки по отделам:", report_by_departments)
