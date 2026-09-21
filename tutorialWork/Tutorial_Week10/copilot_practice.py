# GenAI practice record
# Tool and date: Copilot Chat in Ask mode, 2026-09-15
# Purpose of the function: Calculate a parking fee from visit length and permit status.
# Initial prompt: 
# Write one basic Python function named calculate_parking_fee(hours, has_permit).
# Rules:
# - negative hours return None
# - a permit holder returns 0
# - a non-permit visit of 0 hours returns 0
# - for 1 to 2 hours inclusive, charge 2 dollars per hour
# - after 2 hours, charge 4 dollars for the first 2 hours plus 3 dollars for each additional hour
# Use only if statements and return values. Do not write tests. Explain the conditions after the code.
#
# Initial response summary: It provided the function using ordered if statements.
# Changes after testing: I made a minor correction to the test wording so the function result is clearly treated as the actual value and the expected value is clearly treated as the target result. The logic itself was already correct.
# How the final function works: It returns None for negative hours, 0 for permit holders or zero hours, and calculates the non-permit fee by time.


def calculate_parking_fee(hours, has_permit):
    if hours < 0:
        return None
    if has_permit:
        return 0
    if hours == 0:
        return 0
    if hours <= 2:
        return hours * 2
    return 4 + (hours - 2) * 3


def check_equal(description, actual, expected):
    if actual == expected:
        print("PASS", description)
    else:
        print("FAIL", description, "expected", expected, "got", actual)


def test_calculate_parking_fee():
    # In each check, the function output is the actual value and the number on the right is the expected value.
    check_equal("zero hours without permit", calculate_parking_fee(0, False), 0)
    check_equal("one hour without permit", calculate_parking_fee(1, False), 2)
    check_equal("two hours without permit", calculate_parking_fee(2, False), 4)
    check_equal("three hours without permit", calculate_parking_fee(3, False), 7)
    check_equal("four hours with permit", calculate_parking_fee(4, True), 0)
    check_equal("negative hours without permit", calculate_parking_fee(-1, False), None)


test_calculate_parking_fee()