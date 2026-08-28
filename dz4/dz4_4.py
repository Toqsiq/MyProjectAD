dirty_guests = ["Андрей", "Ольга", "Андрей", "Иван", "Ольга", "Мария", "Иван"]
print("Исходный список с повторами:", dirty_guests)

clean_guests = []

for name in dirty_guests:
    if name not in clean_guests:
        clean_guests.append(name)


print("Список участников без дубликатов:", clean_guests)
