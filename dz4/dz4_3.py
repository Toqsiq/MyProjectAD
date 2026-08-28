import random

plan = 500
print("План продаж для каждого сотрудника:", plan)

sales = []
for i in range(10):
    sales.append(random.randint(100, 1000))

print("Реальные продажи сотрудников:", sales)

bad_employees_count = 0
for s in sales:
    if s < plan:
        bad_employees_count = bad_employees_count + 1


print("Число сотрудников, не выполнивших план:", bad_employees_count)
