items = [
    {"name": "Muffin",      "price": 4.50,      "stock": 8},
    {"name": "Tea",         "price": 3.00,      "stock": 12},
    {"name": "Sandwich",    "price": 7.50,      "stock": 5}
]

total_stock_value = 0

for item in items:
    item_value = item["price"] * item["stock"]
    total_stock_value = total_stock_value + item_value
    print(item["name"], "stock value:", item_value)

print("Total stock value:", total_stock_value)