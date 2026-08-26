# Pop-Up Festival Planner Implementation Guide

This document is a plain-language build plan for the assignment. It does not contain program code. It lists the systems, functions, and data flow you need to implement yourself using the beginner-level structures from the tutorials and self-study files.

## 1. Recommended structure

Keep the program in one Python file unless your tutor later asks for multiple modules. That keeps the design simple and still meets the assignment requirements if the functions are well separated.

The program should be built around these parts:

- a compound data structure to store all acts
- small helper functions for reading, displaying, and updating acts
- one function for the summary calculations
- one readiness-message function
- one menu loop in `main()`
- a simple test harness with `test_` functions

## 2. Data structure for acts

Use a list of dictionaries. This matches the assignment example and stays well within the Week 1 to Week 5 level.

Each dictionary should represent one act and store these fields:

- `name`: the act name
- `stage`: the stage name
- `category`: the category such as music or comedy
- `minutes`: the estimated performance length
- `confirmed`: whether the act is confirmed

Why this structure works:

- a list lets you store multiple acts
- a dictionary gives each act named fields
- it is easy to loop through, print, search, and update
- it does not need classes or advanced features

## 3. Functions you need

### `main()`

This is the entry point of the whole program.

What it does:

- creates or loads the starter acts
- shows the menu repeatedly
- reads the user’s choice
- calls the correct helper function
- stops only when the user chooses quit

How it works:

- `main()` should contain the main loop
- it should not do all the work itself
- it should delegate each task to a smaller function

### `show_menu()`

This function displays the available actions.

What it should show:

- view all acts
- add a new act
- confirm an act
- view acts for one stage
- show summary
- quit

Why it helps:

- keeps the menu text in one place
- makes `main()` shorter and easier to read

### `get_menu_choice()` or `read_choice()`

This function gets the user’s menu selection.

What it should do:

- read input from the user
- return the chosen menu option
- handle unexpected input in a simple way

Beginner-friendly approach:

- accept a number as text
- keep asking until the user enters a valid option

### `display_all_acts(acts)`

This function shows every act in a readable format.

What it should do:

- loop through the list of acts
- print each act clearly
- show all key details
- show whether it is confirmed or still unconfirmed

Why it is needed:

- the assignment requires a readable view of all acts
- it gives the marker a quick way to check the stored data

### `add_act(acts)`

This function adds one new act to the list.

What it should do:

- ask for act name
- ask for stage
- ask for category
- ask for minutes
- ask whether it is confirmed
- create a new dictionary
- append it to the list

Input handling you need here:

- make sure minutes can be turned into a whole number
- make sure the user gives a sensible yes or no answer for confirmation
- keep prompting if the input is not usable

### `confirm_act(acts)`

This function marks an existing act as confirmed.

What it should do:

- ask the user which act to confirm
- search the list for a matching act
- change that act’s `confirmed` value to `True`
- tell the user if the act was found or not found

Simple search rule:

- compare act names exactly or with a case-insensitive match
- keep the method simple so it stays at tutorial level

### `view_stage_acts(acts)`

This function shows only the acts for one chosen stage.

What it should do:

- ask for a stage name
- loop through the acts
- print only the acts whose stage matches the chosen stage
- report if no acts match

Why it matters:

- it meets the requirement to filter by one stage
- it demonstrates using conditionals inside a loop

### `show_summary(acts)`

This function shows the festival summary.

It should calculate:

- total scheduled minutes for all acts
- scheduled minutes that are still unconfirmed
- how many acts are confirmed
- a readiness message based on unconfirmed minutes

This function should mostly collect the results and print them. The actual calculation can be split into smaller helper functions if you want clearer structure.

### `calculate_total_minutes(acts)`

This helper adds up the minutes for every act.

What it does:

- starts at zero
- loops through each act
- adds that act’s minutes to the running total
- returns the final total

### `calculate_unconfirmed_minutes(acts)`

This helper adds up minutes only for acts that are not confirmed.

What it does:

- starts at zero
- loops through the acts
- checks whether `confirmed` is false
- adds the minutes for unconfirmed acts only
- returns the total unconfirmed minutes

### `count_confirmed_acts(acts)`

This helper counts how many acts have confirmed.

What it does:

- starts at zero
- loops through the acts
- increases the count when an act is confirmed
- returns the total count

### `readiness_message(unconfirmed_minutes)`

This helper turns the unconfirmed minutes into the correct message.

Use these rules exactly:

- 0 minutes: Festival line-up is confirmed.
- 1 to 60 minutes: Almost ready.
- 61 to 180 minutes: Several acts still need confirmation.
- more than 180 minutes: Line-up needs urgent attention.

Why this should be its own function:

- it keeps the summary logic clean
- it makes boundary testing easier
- it avoids repeating the same conditional logic elsewhere

### `run_tests()`

This is the simple test harness.

What it should do:

- call each test function
- print which tests passed
- print which tests failed, if any

Keep it simple and readable so a marker can see that testing was done.

## 4. Test functions you should include

Use named test functions beginning with `test_`.

Good beginner-friendly tests for this assignment:

- `test_readiness_message_zero_minutes`
- `test_readiness_message_boundary_60`
- `test_readiness_message_boundary_61`
- `test_total_minutes_with_sample_data`
- `test_unconfirmed_minutes_with_sample_data`
- `test_count_confirmed_acts_with_sample_data`

What these tests prove:

- the readiness message changes correctly at the boundary values
- the summary calculations are correct for normal data
- the program handles confirmed and unconfirmed acts properly

Important testing note:

- keep the tests focused on helper functions where possible
- this avoids needing to fake user input
- it also makes the tests easier to understand and explain

If you discover a bug during development, add a short testing note in your submission or comments explaining what failed and what you changed.


## 5. Input handling systems you need

You do not need advanced validation libraries. Use simple loops and conditionals.

Places where validation matters:

- menu choice input
- minutes input
- yes/no confirmation input
- stage name input
- act name input when searching for confirmation

Simple validation strategy:

- ask for input
- check whether it is acceptable
- if not, explain the issue and ask again

This is enough to satisfy the assignment and stays within the tutorial scope.

## 6. Output systems you need

The program should print clear, readable text for the marker.

Your display functions should show:

- the act name
- the stage
- the category
- the performance length
- the confirmed status

For the summary, print:

- total minutes
- unconfirmed minutes
- confirmed act count
- the readiness message

## 7. Control flow you need

The normal run of the program should follow this flow:

- create the starter acts
- enter the menu loop
- display the menu
- read the choice
- call the matching function
- return to the menu unless the user quits

This is the main structure that shows functional decomposition.

## 8. Starter data you should include

Your program must start with at least four acts already in the list.

Use the assignment’s example idea so the marker can run the program immediately without typing data first.

Keep the starter set varied:

- at least one confirmed act
- at least one unconfirmed act
- more than one stage
- more than one category

## 9. Suggested design explanation for your presentation

When you explain your design, keep the reasoning simple:

- a list of dictionaries is easy to loop through and update
- helper functions keep each task small and readable
- the summary calculations are separated from the menu logic
- the readiness message is separate so boundary rules are easier to test
- tests focus on the functions that do the real work

## 10. A simple checklist before you code

- choose a list of dictionaries for the act store
- write `main()` and the menu loop first
- build the display functions
- add the search and update functions
- build the summary calculations
- add the readiness-message helper
- write the tests
- run the program and check the menu paths one by one

This is the full system map you need before writing the actual program.

## 11. Suggested function names to use

If you want a clean beginner-friendly structure, these names fit the assignment well. You do not have to use every name exactly as written, but keeping them close will make the design easier to explain.

### Main program functions

- `main()` - starts the program and controls the menu loop
- `show_menu()` - prints the available menu options
- `get_menu_choice()` - reads and validates the user’s menu selection

### Act display and update functions

- `display_all_acts(acts)` - shows every act in the list
- `add_act(acts)` - asks for a new act and adds it to the list
- `confirm_act(acts)` - finds an act and marks it as confirmed
- `view_stage_acts(acts)` - shows only the acts for one stage

### Summary helper functions

- `calculate_total_minutes(acts)` - adds all act minutes together
- `calculate_unconfirmed_minutes(acts)` - adds only the minutes for unconfirmed acts
- `count_confirmed_acts(acts)` - counts how many acts are confirmed
- `readiness_message(unconfirmed_minutes)` - returns the correct readiness text
- `show_summary(acts)` - prints the full summary using the helper results

### Testing functions

- `run_tests()` - calls all test functions and prints the results
- `test_readiness_message_zero_minutes()` - checks the 0-minute boundary
- `test_readiness_message_boundary_60()` - checks the 60-minute boundary
- `test_readiness_message_boundary_61()` - checks the 61-minute boundary
- `test_total_minutes_with_sample_data()` - checks the total-minute calculation
- `test_unconfirmed_minutes_with_sample_data()` - checks the unconfirmed-minute calculation
- `test_count_confirmed_acts_with_sample_data()` - checks the confirmed-act count

### Optional small helpers

If you want to keep the input logic tidy, you can also add a few tiny helpers:

- `read_minutes()` - keeps asking until the user enters a valid whole number
- `read_yes_no()` - keeps asking until the user gives a yes or no answer
- `find_act_by_name(acts, act_name)` - searches for one act in the list

These helpers are still simple enough for the first six weeks because they only use loops, conditionals, input, and list/dictionary access.

## 12. Recommended responsibility split

Use this split so each function stays small:

- `main()` should not do calculations
- `show_summary()` should not search for acts
- `readiness_message()` should only decide the text for the unconfirmed-minute range
- display functions should only print
- helper functions should return values that other functions can use

That separation makes the program easier to test, explain, and mark.