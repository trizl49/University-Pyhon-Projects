from dataclasses import dataclass


@dataclass
class Act:
    name: str
    stage: str
    category: str
    minutes: int
    confirmed: bool


### TEST DATA ###

def create_starter_acts():
    return [
        Act("The Midnight Tacos", "Main", "music", 45, True),
        Act("Laser Koala", "Garden", "dance", 30, False),
        Act("Quiet Volcano", "Acoustic", "music", 40, True),
        Act("Jokes About Bread", "Main", "comedy", 25, False),
    ]


### MENU DISPLAY ###

def print_menu():
    print()
    print("Pop-Up Festival Planner")
    print("1. View all acts")
    print("2. Add a new act")
    print("3. Mark an act as confirmed")
    print("4. View acts for one stage")
    print("5. View festival summary")
    print("6. Run tests")
    print("7. Quit")


### DISPLAY ALL ACTS ###

def display_all_acts(acts):
    if not acts:
        print("There are no acts to display.")
        return

    count = 1

    for act in acts:
        print(str(count) + ". " + format_act(act))
        count = count + 1


### ADDING NEW ACTS ###

def add_new_act(acts):
    name = input("Enter the act name: ")
    stage = input("Enter the stage name: ")
    category = input("Enter the act category: ")
    minutes = int(input("Enter the act duration in minutes: "))
    confirmed = is_confirmed("Is the act confirmed? (y/n): ")

    acts.append(Act(name, stage, category, minutes, confirmed))
    print("Act added.")


def format_act(act):
    if act.confirmed:
        status_text = "confirmed"
    else:
        status_text = "unconfirmed"

    return (
        act.name
        + " | Stage: " + act.stage
        + " | Category: " + act.category
        + " | " + str(act.minutes) + " minutes"
        + " | " + status_text
    )


### CONFIRMING ACTS ###

def confirm_act(acts, name):
    index = find_act_index_by_name(acts, name)

    if index == -1:
        return False, "No act with that name was found."

    if acts[index].confirmed:
        return False, "That act is already confirmed."

    acts[index].confirmed = True
    return True, "Act marked as confirmed."


def mark_act_as_confirmed(acts):
    name = input("Enter the act name to confirm: ")
    success, message = confirm_act(acts, name)
    print(message)
    return success


def is_confirmed(prompt):
    response = input(prompt)

    while response != "y" and response != "n":
        print("Please answer with y or n.")
        response = input(prompt)

    return response == "y"


### SEARCHING ACTS ###

def find_act_index_by_name(acts, name):
    index = 0

    for act in acts:
        if act.name == name:
            return index
        index = index + 1

    return -1


def find_acts_for_stage(acts, stage):
    matches = []

    for act in acts:
        if act.stage == stage:
            matches.append(act)

    return matches


def display_acts_for_stage(acts, stage):
    matches = find_acts_for_stage(acts, stage)

    if not matches:
        print("No acts were found for stage:", stage)
        return

    print("Acts for stage:", stage)
    count = 1

    for act in matches:
        print(str(count) + ". " + format_act(act))
        count = count + 1


#### SUMMARY MESSAGE ###

def print_summary(acts):
    total_minutes = total_scheduled_minutes(acts)
    pending_minutes = unconfirmed_minutes(acts)
    confirmed_count = count_confirmed_acts(acts)

    print("Festival summary")
    print("Total scheduled minutes:", total_minutes)
    print("Unconfirmed minutes:", pending_minutes)
    print("Confirmed acts:", confirmed_count)
    print("Readiness:", readiness_message(pending_minutes))


### SUMMARY COMPONENTS ###

def total_scheduled_minutes(acts):
    total = 0

    for act in acts:
        total = total + act.minutes

    return total


def unconfirmed_minutes(acts):
    total = 0

    for act in acts:
        if not act.confirmed:
            total = total + act.minutes

    return total


def count_confirmed_acts(acts):
    count = 0

    for act in acts:
        if act.confirmed:
            count = count + 1

    return count


def readiness_message(unconfirmed_total):
    if unconfirmed_total == 0:
        return "Festival line-up is confirmed."
    if unconfirmed_total <= 60:
        return "Almost ready."
    if unconfirmed_total <= 180:
        return "Several acts still need confirmation."
    return "Line-up needs urgent attention."


### MENU STUFF ###

def main():
    festival_acts = create_starter_acts()
    choice = ""

    while choice != "7":
        print_menu()
        choice = input("Choose an option: ")

        if choice == "1":
            display_all_acts(festival_acts)
        elif choice == "2":
            add_new_act(festival_acts)
        elif choice == "3":
            mark_act_as_confirmed(festival_acts)
        elif choice == "4":
            stage = input("Enter the stage name: ")
            display_acts_for_stage(festival_acts, stage)
        elif choice == "5":
            print_summary(festival_acts)
        elif choice == "6":
            run_tests()
        elif choice == "7":
            print("Goodbye")
        else:
            print("Please choose 1, 2, 3, 4, 5, 6, or 7.")


### TESTS ###

def check(actual, expected, description):
    if actual == expected:
        print("PASS:", description)
    else:
        print("FAIL:", description, "| expected", expected, "but got", actual)


def test_readiness_message_boundaries():
    check(readiness_message(0), "Festival line-up is confirmed.", "0 unconfirmed minutes")
    check(readiness_message(60), "Almost ready.", "60 minutes is still 'Almost ready' (boundary)")
    check(readiness_message(61), "Several acts still need confirmation.", "61 minutes tips into the next message (boundary)")
    check(readiness_message(180), "Several acts still need confirmation.", "180 minutes is the top of that range (boundary)")
    check(readiness_message(181), "Line-up needs urgent attention.", "181 minutes tips into urgent (boundary)")


def test_total_scheduled_minutes():
    acts = create_starter_acts()

    check(total_scheduled_minutes(acts), 140, "total minutes for the starter acts")
    check(total_scheduled_minutes([]), 0, "total minutes for an empty list of acts")


def test_unconfirmed_minutes_and_confirmed_count():
    acts = create_starter_acts()

    check(unconfirmed_minutes(acts), 55, "unconfirmed minutes for the starter acts")
    check(count_confirmed_acts(acts), 2, "number of confirmed acts in the starter data")


def test_find_act_index_by_name():
    acts = create_starter_acts()

    check(find_act_index_by_name(acts, "Quiet Volcano"), 2, "find an act that exists")
    check(find_act_index_by_name(acts, "Test Act"), -1, "find an act that does not exist")


def test_find_acts_for_stage():
    acts = create_starter_acts()

    main_acts = find_acts_for_stage(acts, "Main")
    check(len(main_acts), 2, "two acts are booked on the Main stage")

    empty_acts = find_acts_for_stage(acts, "Test Act")
    check(len(empty_acts), 0, "no acts are found for a stage that has none")


def test_confirm_act_updates_the_record():
    acts = create_starter_acts()

    success, message = confirm_act(acts, "Laser Koala")
    check(success, True, "Laser Koala can be confirmed through the confirm_act function")
    check(message, "Act marked as confirmed.", "confirmation message is correct")
    check(acts[1].confirmed, True, "Laser Koala is confirmed after the function runs")

    success, message = confirm_act(acts, "Laser Koala")
    check(success, False, "already confirmed acts are not changed again")
    check(message, "That act is already confirmed.", "already-confirmed message is correct")


def run_tests():
    print("Running tests...")
    test_readiness_message_boundaries()
    test_total_scheduled_minutes()
    test_unconfirmed_minutes_and_confirmed_count()
    test_find_act_index_by_name()
    test_find_acts_for_stage()
    test_confirm_act_updates_the_record()
    print("Tests finished.")


main()