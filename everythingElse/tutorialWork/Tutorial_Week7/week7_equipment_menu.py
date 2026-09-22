import csv
from dataclasses import dataclass


@dataclass
class Equipment:
    name: str
    location: str
    count: int


def load_equipment(filename: str) -> list[Equipment]:
    equipment: list[Equipment] = []

    try:
        with open(filename, "r", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                try:
                    item = Equipment(
                        row["name"],
                        row["location"],
                        int(row["count"])
                    )
                    equipment.append(item)
                except (KeyError, ValueError):
                    print("Skipping an invalid equipment row.")
    except FileNotFoundError:
        print("No equipment file found. Starting with an empty list.")

    return equipment


def save_equipment(filename: str, equipment: list[Equipment]) -> None:
    with open(filename, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["name", "location", "count"])

        for item in equipment:
            writer.writerow([item.name, item.location, item.count])


def display_equipment(equipment: list[Equipment]) -> None:
    if len(equipment) == 0:
        print("There is no equipment to display.")

    for item in equipment:
        print(f"{item.name}: {item.count} in {item.location}")


def change_count(equipment: list[Equipment], name: str, new_count: int) -> bool:
    for item in equipment:
        if item.name.lower() == name.lower():
            item.count = new_count
            return True

    return False


def print_menu() -> None:
    print("\n1. List equipment")
    print("2. Change an item count")
    print("3. Save equipment")
    print("4. Quit")


def main() -> None:
    filename = "equipment.csv"
    equipment = load_equipment(filename)
    choice = ""

    while choice != "4":
        print_menu()
        choice = input("Choose an option: ")

        if choice == "1":
            display_equipment(equipment)
        elif choice == "2":
            name = input("Item name: ")

            try:
                new_count = int(input("New count: "))
                if new_count < 0:
                    print("Count cannot be negative.")
                elif change_count(equipment, name, new_count):
                    print("Count updated.")
                else:
                    print("Item not found.")
            except ValueError:
                print("Please enter a whole number.")
        elif choice == "3":
            save_equipment(filename, equipment)
            print("Equipment saved.")
        elif choice != "4":
            print("Please choose 1, 2, 3, or 4.")


main()