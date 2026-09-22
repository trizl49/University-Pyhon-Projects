import csv
from dataclasses import dataclass


@dataclass
class Order:
    item: str
    category: str
    quantity: int


def read_orders(filename: str) -> list[Order]:
    orders: list[Order] = []

    with open(filename, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            order = Order(
                row["item"],
                row["category"],
                int(row["quantity"])
            )
            orders.append(order)

    return orders


def print_large_orders(orders: list[Order]) -> None:
    for order in orders:
        if order.quantity >= 3:
            print(order.item)


def main() -> None:
    orders = read_orders("cafe_orders.csv")
    print_large_orders(orders)


main()