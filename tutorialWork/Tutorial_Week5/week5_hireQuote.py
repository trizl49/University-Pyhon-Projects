def get_non_negative_number(prompt):
    # Read and return a number that is zero or greater.
    number = float(input(prompt))

    while number < 0:
        print("Please enter zero or more.")
        number = float(input(prompt))

    return number


def get_yes_no(prompt):
    # Read and return a valid yes/no answer.
    answer = input(prompt)

    while answer != "y" and answer != "n":
        print("Please enter y or n.")
        answer = input(prompt)

    return answer


def calculate_daily_hire_cost(daily_rate, days):
    # Calculate the hire charge: daily rate multiplied by days.
    return daily_rate * days


def calculate_insurance_cost(days, wants_insurance):
    # If insurance was selected, charge $4 per day; otherwise charge $0.
    if wants_insurance == "y":
        insurance_cost = days * 4
    else:
        insurance_cost = 0

    return insurance_cost


def calculate_deposit(daily_rate):
    # Calculate the refundable deposit: two days of hire.
    return daily_rate * 2


def calculate_total_due_today(hire_cost, insurance_cost, deposit):
    # Add the hire cost, insurance cost, and deposit.
    return hire_cost + insurance_cost + deposit


def collect_quote_inputs():
    # Read all information needed for the hire quote.
    daily_rate = get_non_negative_number("Daily hire rate: ")
    days = get_non_negative_number("Number of hire days: ")
    wants_insurance = get_yes_no("Add insurance? y/n: ")

    return daily_rate, days, wants_insurance


def calculate_hire_quote(daily_rate, days, wants_insurance):
    # Coordinate the calculations needed for the hire quote.
    hire_cost = calculate_daily_hire_cost(daily_rate, days)
    insurance_cost = calculate_insurance_cost(days, wants_insurance)
    deposit = calculate_deposit(daily_rate)
    total_due_today = calculate_total_due_today(hire_cost, insurance_cost, deposit)

    return hire_cost, insurance_cost, deposit, total_due_today


def display_hire_quote(hire_cost, insurance_cost, deposit, total_due_today):
    # Display the completed hire quote.
    print("Hire cost:", hire_cost)
    print("Insurance:", insurance_cost)
    print("Refundable deposit:", deposit)
    print("Total due today:", total_due_today)


def main():
    # Coordinate the main program flow.
    print("Equipment hire quote")
    daily_rate, days, wants_insurance = collect_quote_inputs()
    hire_cost, insurance_cost, deposit, total_due_today = calculate_hire_quote(
        daily_rate,
        days,
        wants_insurance
    )
    display_hire_quote(hire_cost, insurance_cost, deposit, total_due_today)


main()