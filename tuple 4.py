

food_prices = [
    ("Apple", 1.50),
    ("Steak", 15.99),
    ("Bread", 2.50),
    ("Salmon", 12.00),
    ("Cheese", 4.75),
    ("Milk", 3.20)
]

sorted_food_prices = sorted(food_prices, key=lambda x: x[1], reverse=True)


print(sorted_food_prices)
