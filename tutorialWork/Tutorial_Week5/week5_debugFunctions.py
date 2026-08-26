def calculate_rectangle_area(width, height):
    area = width * height
    
    return area


def calculate_material_cost(area, cost_per_square_metre):
    return cost_per_square_metre * area


def display_cost(area, total_cost):
    print("Area:", area)
    print("Total cost:", total_cost)


def main():
    width = 4
    height = 3
    cost_per_square_metre = 8

    area = calculate_rectangle_area(width, height)
    total_cost = calculate_material_cost(cost_per_square_metre, area)
    display_cost(area, total_cost)


main()