weight = float(input("Масса отправления (кг): "))
length = float(input("Длина (см): "))
width = float(input("Ширина (см): "))
height = float(input("Высота (см): "))
distance = float(input("Расстояние доставки (км): "))

dimensions_sum = length + width + height

if (
    dimensions_sum <= 150
    and length <= 100
    and width <= 100
    and height <= 100
    and weight <= 10
    and 3 <= distance <= 10
):
    print("Отправление является малогабаритным")
else:
    print("Отправление является обычным")
