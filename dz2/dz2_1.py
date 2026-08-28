name = input("Введите название товара: ")
price = float(input("Введите цену за единицу: "))
quantity = int(input("Введите количество: "))
action = input("Учитствует в акции (да/нет): ")

total = price * quantity

if quantity >= 5:
    total = total - (total * 0.10)

if action == "да":
    total = total - (total * 0.15)

print("Итоговая сумма к оплате:", round(total, 2), "руб.")
