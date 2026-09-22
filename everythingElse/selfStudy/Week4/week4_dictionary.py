products = [
    {"name": "Pen", "stock": 10},
    {"name": "Notebook", "stock": 0},
    {"name": "Ruler", "stock": 3}
]

in_stock = 0
for product in products:
    if product["stock"] > 0:
        in_stock = in_stock + 1
print(in_stock) 