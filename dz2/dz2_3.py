name = input("Введите имя клиента: ")
age = int(input("Введите возраст: "))
orders = int(input("Введите количество заказов: "))
spent = float(input("Введите сумму потраченных средств: "))

if age > 60:
    print("Клиент получает скидку")
elif orders >= 4 and spent > 5000:
    print("Клиент получает скидку")
else:
    print("Клиент не получает скидку")
