import random

wholesale_prices = []

for i in range(10):
    wholesale_prices.append(random.randint(100, 1000))
print("Закупочные цены поставщика:", wholesale_prices)

retail_prices = []

for price in wholesale_prices:
    new_price = price * 1.18
    new_price = round(new_price, 2)
    retail_prices.append(new_price)

print("Цены в магазине после наценки 18%:", retail_prices)
