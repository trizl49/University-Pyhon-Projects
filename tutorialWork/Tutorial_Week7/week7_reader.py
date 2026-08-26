import csv

def read_file(filename: str) -> list[dict]:
    records = [

    ]

    with open(filename, "r") as file:
        reader = csv.reader(file)
        header = next(reader)

        for row in reader:
            catagory = row[0]
            species = row[1]
            amount = str(row[2])

    return records


def calculate_something(requests: list[dict]):
    total = 0

    return total


def main() -> None:
    total = read_file("farm_list.csv")
    calculate_something(total)