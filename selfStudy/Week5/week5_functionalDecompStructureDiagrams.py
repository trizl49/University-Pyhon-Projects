def read_temperatures():
    temperatures = []
    for day_number in range(5):
        temperature = float(input("Temperature: "))
        temperatures.append(temperature)
    return temperatures

def calculate_average(temperatures):
    total = 0
    for temperature in temperatures:
        total = total + temperature
    return total / len(temperatures)

def display_average(average):
    print("Average temperature:", average)

def main():
    temperatures = read_temperatures()
    average = calculate_average(temperatures)
    display_average(average)

main() 