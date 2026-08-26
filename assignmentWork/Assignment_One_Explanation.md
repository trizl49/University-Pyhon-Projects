# Assignment One Explanation

## Purpose
This program is a console-based planner for a small pop-up festival. It stores acts, lets the user add and confirm acts, shows acts for one stage, and prints a simple summary.

## Data Model
The program uses a dataclass called `Act`. Each act stores:

- name
- stage
- category
- minutes
- confirmed

The `sample_acts()` function returns four starter acts so the marker can run the program straight away.

## Main Menu
The `print_menu()` function shows the available choices. The `main()` function keeps the program running until the user chooses to quit.

The menu options are:

1. View all acts
2. Add a new act
3. Mark an act as confirmed
4. View acts for one stage
5. View festival summary
6. Run tests
7. Quit

## Display and Search
`format_act()` turns one act into one readable line of text.

`display_all_acts()` prints every act with a number.

`find_acts_for_stage()` returns only the acts for one stage. It compares the stage names in lower case so `Main` and `main` match.

`display_acts_for_stage()` shows the matching acts or prints a message if none are found.

`find_act_index_by_name()` searches for an act name and returns its position in the list.

## Input Handling
The helper functions `get_non_empty_text()`, `get_positive_int()`, and `get_yes_no()` keep asking until the user gives a sensible answer.

These functions use simple `while` loops and `if` checks rather than `try` and `except`. That keeps the code close to the material from the first six weeks.

## Adding and Confirming Acts
`add_new_act()` asks the user for the new act details and adds it to the list.

Before adding a new act, the program checks whether the name already exists.

`mark_act_as_confirmed()` finds an act by name and changes its `confirmed` value to `True`.

## Summary Calculations
`total_scheduled_minutes()` adds the minutes for all acts.

`unconfirmed_minutes()` adds only the minutes for acts that are not confirmed.

`count_confirmed_acts()` counts how many acts are confirmed.

`readiness_message()` returns the required message:

- 0 unconfirmed minutes: Festival line-up is confirmed.
- 1 to 60 unconfirmed minutes: Almost ready.
- 61 to 180 unconfirmed minutes: Several acts still need confirmation.
- More than 180 unconfirmed minutes: Line-up needs urgent attention.

`print_summary()` puts those values together in one summary display.

## Testing
The program includes a simple test harness:

- `check_equal()` prints PASS or FAIL
- each `test_...()` function checks one part of the program
- `run_tests()` runs all tests in one place

The tests cover:

- formatting one act
- filtering by stage
- summary totals
- readiness message boundaries
- finding an act by name

The boundary tests for 60 and 61 minutes were kept because an earlier version of the summary logic grouped them incorrectly.

## How to Run
Run the normal program by opening [Assignment_One.py](/mnt/HDD/KIT101_code/assignmentWork/Assignment_One.py) and running it directly.

Choose menu option 6 to run the tests.

## Why This Structure Works
The code is split into small functions so each part has one job. That makes it easier to read, test, and explain.

The dataclass keeps the act records tidy, and the list of acts gives the program a compound data structure that can grow as new acts are added.

The solution avoids file input, external packages, and `try` and `except`, which keeps it within the course content.