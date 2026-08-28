import tasks

print(" Задание 1.1")
user_dist = float(input("расстояние в км: "))
delivery_price = tasks.calculate_delivery_price(user_dist)
print("Стоимость:", delivery_price, "руб.")


print(" Задание 1.2")
user_sales = float(input("сумму продаж : "))
user_plan = float(input("план продаж: "))
premium_price = tasks.calculate_premium(user_sales, user_plan)
print("премия продавца:", premium_price, "руб.")


print("Задание 1.3")
user_deposit = float(input("сумму вклада: "))
deposit_profit = tasks.calculate_deposit_profit(user_deposit)
print("Прибыль за 18 месяцев:", deposit_profit, "руб.")


print(" Задание 2.1")
t_name = input("название товара: ")
t_price = float(input("цена за 1 шт: "))
t_qty = int(input("количество товара: "))
t_action = input("участвует в акции? (да/нет): ")
shop_total = tasks.calculate_shop_total(t_name, t_price, t_qty, t_action)
print("сумма к оплате за товар " + t_name + ":", shop_total, "руб.")


print(" Задание 2.2")
u_guests = int(input(" количество гостей: "))
table_verdict = tasks.choose_restaurant_table(u_guests)
print("итог:", table_verdict)


print(" Задание 2.3")
c_name = input("имя клиента: ")
c_age = int(input("возраст клиента: "))
c_orders = int(input("количество прошлых заказов: "))
c_spent = float(input("сумма прошлых трат:"))
discount_verdict = tasks.check_client_discount(c_name, c_age, c_orders, c_spent)
print(discount_verdict)


print(" Задание 2.4")
p_weight = float(input("вес посылки (кг): "))
p_len = float(input("длина посылки (см): "))
p_wid = float(input("ширина посылки (см): "))
p_hei = float(input("высота посылки (см): "))
parcel_verdict = tasks.check_parcel_size(p_weight, p_len, p_wid, p_hei)
print("Категория :", parcel_verdict)


print(" Задание 4.1")
ratings_input = input("рейтинги сотрудников: ")
real_ratings_list = [int(x) for x in ratings_input.split()]
best_rating = tasks.find_highest_rating(real_ratings_list)
print("Наибольший рейтинг из введенных:", best_rating)


print(" Задание 4.2")
prices_input = input("закупочные цены : ")
real_prices_list = [float(x) for x in prices_input.split()]
final_retail_prices = tasks.calculate_retail_prices(real_prices_list)
print("Цены после наценки 18%:", final_retail_prices)


print(" Задание 4.3")
plan_val = int(input(" план продаж: "))
sales_input = input("реальные продажи: ")
real_sales_list = [int(x) for x in sales_input.split()]
failed_count = tasks.count_failed_employees(real_sales_list, plan_val)
print("Количество сотрудников, не выполнивших план:", failed_count)


print(" Задание 4.4")
guests_input = input("имена гостей: ")
real_guests_list = guests_input.split()
final_clean_guests = tasks.remove_guest_duplicates(real_guests_list)
print("Список участников без повторений:", final_clean_guests)
