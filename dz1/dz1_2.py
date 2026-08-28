sales = float(input("Введите сумму продаж за месяц: "))
plan = float(input("Введите план продаж: "))


if sales > plan:

    premium = (sales - plan) * 0.10
else:

    premium = 0


print("Размер премии сотрудника:", premium, "руб.")
