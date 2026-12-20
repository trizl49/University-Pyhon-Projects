def read_rainfall(filename: str) -> list[float]:
    readings: list[float] = []

    with open(filename, "r") as file:
        for line in file:
            clean_line = line.strip()

            if clean_line != "":
                try:
                    reading = float(clean_line)
                    readings.append(reading)
                except ValueError:
                    print("Skipping invalid rainfall reading:", clean_line)

    return readings


def calculate_total(values: list[float]) -> float:
    total = 0.0

    for value in values:
        total = total + value

    return total


def main() -> None:
    readings = read_rainfall("rainfall.txt")
    total = calculate_total(readings)
    print("Total rainfall:", total)


main()