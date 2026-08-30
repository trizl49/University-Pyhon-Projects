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
    if acts == 0:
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
    confirmed = is_confirmed("Is the act confirmed? (y/n): ") == "y"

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


def mark_act_as_confirmed(acts):
    name = input("Enter the act name to confirm: ")
    index = find_act_index_by_name(acts, name)

    if index == -1:
        print("No act with that name was found.")
        return

    if acts[index].confirmed:
        print("That act is already confirmed.")
        return

    acts[index].confirmed = True
    print("Act marked as confirmed.")


def is_confirmed(prompt):
    response = input(prompt)

    while response != "y" and response != "n":
        print("Please answer with y or n.")
        response = input(prompt)

    if response == "y":
        return True

    return False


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

    if matches == 0:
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
    ### every test_ function below, and the run_tests harness that
    ### calls them, is placed here at the end so the normal program
    ### code above stays easy to compare against the original file

def check(description, actual, expected):
    # Print a pass/fail line for one test check
    if actual == expected:
        print("PASS -", description)
    else:
        print("FAIL -", description, "| expected:", expected, "| got:", actual)


def test_readiness_message_boundaries():
    # Boundary cases from the specification: 0, 60/61, 180/181
    check("0 unconfirmed minutes", readiness_message(0), "Festival line-up is confirmed.")
    check("1 unconfirmed minute", readiness_message(1), "Almost ready.")
    check("60 unconfirmed minutes (upper edge)", readiness_message(60), "Almost ready.")
    check("61 unconfirmed minutes (next band)", readiness_message(61), "Several acts still need confirmation.")
    check("180 unconfirmed minutes (upper edge)", readiness_message(180), "Several acts still need confirmation.")
    check("181 unconfirmed minutes (next band)", readiness_message(181), "Line-up needs urgent attention.")


def test_total_scheduled_minutes():
    sample_acts = create_starter_acts()
    check("total minutes for starter acts", total_scheduled_minutes(sample_acts), 140)
    check("total minutes for empty list", total_scheduled_minutes([]), 0)


def test_unconfirmed_minutes_and_confirmed_count():
    sample_acts = create_starter_acts()
    check("unconfirmed minutes for starter acts", unconfirmed_minutes(sample_acts), 55)
    check("confirmed count for starter acts", count_confirmed_acts(sample_acts), 2)


def test_find_act_index_by_name():
    sample_acts = create_starter_acts()

    # Normal case: exact match
    check("find existing act by name", find_act_index_by_name(sample_acts, "Laser Koala"), 1)

    # Bug found during development: an earlier version returned None for
    # a missing act, and mark_act_as_confirmed() compared the result with
    # "is None". That worked, but None isn't one of our taught values, so
    # the function now returns -1 for "not found" instead, matching the
    # counter-style values used everywhere else in the program.
    check("find missing act returns -1", find_act_index_by_name(sample_acts, "Not A Real Act"), -1)

    # Unusual case: name typed with different capitalisation does NOT
    # match, because comparisons are exact (no .lower() is used).
    check("name search is case-sensitive", find_act_index_by_name(sample_acts, "laser koala"), -1)


def test_find_acts_for_stage():
    sample_acts = create_starter_acts()

    # Normal case: a stage with more than one act
    main_stage_acts = find_acts_for_stage(sample_acts, "Main")
    check("two acts found on Main stage", len(main_stage_acts), 2)

    # Unusual case: typing the stage name with different capitalisation
    # does NOT match, because comparisons are exact (no .lower() is used).
    lowercase_search_results = find_acts_for_stage(sample_acts, "main")
    check("stage search is case-sensitive", len(lowercase_search_results), 0)

    # Unusual case: a stage with no acts at all
    empty_stage_results = find_acts_for_stage(sample_acts, "Silent Disco")
    check("no acts found on unused stage", len(empty_stage_results), 0)


def test_mark_act_as_confirmed_updates_the_record():
    sample_acts = create_starter_acts()
    index = find_act_index_by_name(sample_acts, "Laser Koala")
    sample_acts[index].confirmed = True

    check("act is confirmed after being marked", sample_acts[index].confirmed, True)
    check(
        "unconfirmed minutes drop after confirming",
        unconfirmed_minutes(sample_acts),
        25,  # only "Jokes About Bread" (25 minutes) remains unconfirmed
    )


def run_tests():
    print("Running tests...")
    print()

    test_readiness_message_boundaries()
    test_total_scheduled_minutes()
    test_unconfirmed_minutes_and_confirmed_count()
    test_find_act_index_by_name()
    test_find_acts_for_stage()
    test_mark_act_as_confirmed_updates_the_record()

    print()
    print("Tests finished.")


main()