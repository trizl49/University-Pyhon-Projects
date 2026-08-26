def get_non_negative_number(prompt):
    number = float(input(prompt))

    while number < 0:
        print("Please enter zero or more.")
        number = float(input(prompt))

    return number


def calculate_area(width, height):
    return width * height


def calculate_paint_required(area):
    return area / 10


def display_result(area, litres):
    print("Wall area:", area)
    print("Paint required:", litres, "litres")


def main():
    width = get_non_negative_number("Width: ")
    height = get_non_negative_number("Height: ")
    area = calculate_area(width, height)
    litres = calculate_paint_required(area)
    display_result(area, litres)


main()