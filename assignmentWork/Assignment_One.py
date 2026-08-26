from dataclasses import dataclass


# @dataclass
# class Act:
#     name: str
#     stage: str
#     category: str
#     minutes: int
#     confirmed: bool


# def acts():
#     return [
#     Act("The Midnight Tacos", "Main", "music", 45, True),
#     Act("Laser Koala", "Garden", "dance", 30, False),
#     Act("Quiet Volcano", "Acoustic", "music", 40, True),
#     Act("Jokes About Bread", "Main", "comedy", 25, False),
#     ]


# def print_menu():
#     print()
#     print("Pop-Up Festival Planner")
#     print("1. View all acts")
#     print("2. Add a new act")
#     print("3. Mark an act as confirmed")
#     print("4. View acts for one stage")
#     print("5. View festival summary")
#     print("6. Run tests")
#     print("7. Quit")


# def format_act(act):
#     status_text = "confirmed" if act.confirmed else "unconfirmed"
#     return (
#         act.name
#         + " | Stage: " + act.stage
#         + " | Category: " + act.category
#         + " | " + str(act.minutes) + " minutes"
#         + " | " + status_text
#     )


# def display_all_acts(acts):
#     if len(acts) == 0:
#         print("There are no acts to display.")
#         return

#     count = 1

#     for act in acts:
#         print(str(count) + ". " + format_act(act))
#         count = count + 1


# def find_acts_for_stage(acts, stage):
#     matches = []
#     stage_text = stage.lower()

#     for act in acts:
#         if act.stage.lower() == stage_text:
#             matches.append(act)

#     return matches


# def display_acts_for_stage(acts, stage):
#     matches = find_acts_for_stage(acts, stage)

#     if len(matches) == 0:
#         print("No acts were found for stage:", stage)
#         return

#     print("Acts for stage:", stage)
#     count = 1

#     for act in matches:
#         print(str(count) + ". " + format_act(act))
#         count = count + 1


# def find_act_index_by_name(acts, name):
#     index = 0

#     for act in acts:
#         if act.name.lower() == name.lower():
#             return index
#         index = index + 1

#     return None


def get_non_empty_text(prompt):
    text = input(prompt).strip()

    while text == "":
        print("Please enter some text.")
        text = input(prompt).strip()

    return text


def get_positive_int(prompt):
    text = input(prompt).strip()

    while not text.isdigit() or int(text) == 0:
        print("Please enter a whole number greater than zero.")
        text = input(prompt).strip()

    return int(text)


def get_yes_no(prompt):
    response = input(prompt).strip().lower()

    while response != "y" and response != "n":
        print("Please answer with y or n.")
        response = input(prompt).strip().lower()

    if response == "y":
        return True

    return False


def add_new_act(acts):
    name = get_non_empty_text("Act name: ")

    if find_act_index_by_name(acts, name) is not None:
        print("An act with that name already exists.")
        return

    stage = get_non_empty_text("Stage: ")
    category = get_non_empty_text("Category: ")
    minutes = get_positive_int("Estimated minutes: ")
    confirmed = get_yes_no("Confirmed? (y/n): ")

    acts.append(Act(name, stage, category, minutes, confirmed))
    print("Act added.")


# def mark_act_as_confirmed(acts):
#     name = get_non_empty_text("Enter the act name to confirm: ")
#     index = find_act_index_by_name(acts, name)

#     if index is None:
#         print("No act with that name was found.")
#         return

#     if acts[index].confirmed:
#         print("That act is already confirmed.")
#         return

#     acts[index].confirmed = True
#     print("Act marked as confirmed.")


# def total_scheduled_minutes(acts):
#     total = 0

#     for act in acts:
#         total = total + act.minutes

#     return total


# def unconfirmed_minutes(acts):
#     total = 0

#     for act in acts:
#         if not act.confirmed:
#             total = total + act.minutes

#     return total


# def count_confirmed_acts(acts):
#     count = 0

#     for act in acts:
#         if act.confirmed:
#             count = count + 1

#     return count


# def readiness_message(unconfirmed_total):
#     if unconfirmed_total == 0:
#         return "Festival line-up is confirmed."
#     if unconfirmed_total <= 60:
#         return "Almost ready."
#     if unconfirmed_total <= 180:
#         return "Several acts still need confirmation."
#     return "Line-up needs urgent attention."


# def print_summary(acts):
#     total_minutes = total_scheduled_minutes(acts)
#     pending_minutes = unconfirmed_minutes(acts)
#     confirmed_count = count_confirmed_acts(acts)

#     print("Festival summary")
#     print("Total scheduled minutes:", total_minutes)
#     print("Unconfirmed minutes:", pending_minutes)
#     print("Confirmed acts:", confirmed_count)
#     print("Readiness:", readiness_message(pending_minutes))


def check_equal(description, actual, expected):
    if actual == expected:
        print("PASS", description)
    else:
        print("FAIL", description, "expected", expected, "got", actual)


def test_format_act():
    act = acts()
    check_equal(
        "format confirmed act",
        format_act(act[0]),
        "The Midnight Tacos | Stage: Main | Category: music | 45 minutes | confirmed",
    )


def test_stage_filtering():
    act = acts()
    check_equal("main stage count", len(find_acts_for_stage(act, "Main")), 2)
    check_equal("case-insensitive stage search", len(find_acts_for_stage(act, "garden")), 1)
    check_equal("missing stage count", len(find_acts_for_stage(act, "Pool")), 0)


def test_summary_calculations():
    act = acts()
    check_equal("total minutes", total_scheduled_minutes(act), 140)
    check_equal("unconfirmed minutes", unconfirmed_minutes(act), 55)
    check_equal("confirmed act count", count_confirmed_acts(act), 2)


def test_readiness_message_boundaries():
    check_equal("readiness at zero", readiness_message(0), "Festival line-up is confirmed.")
    check_equal("readiness at 60", readiness_message(60), "Almost ready.")
    check_equal(
        "readiness at 61",
        readiness_message(61),
        "Several acts still need confirmation.",
    )
    check_equal(
        "readiness at 180",
        readiness_message(180),
        "Several acts still need confirmation.",
    )
    check_equal(
        "readiness above 180",
        readiness_message(181),
        "Line-up needs urgent attention.",
    )


def test_find_act_index_by_name():
    act = acts()
    check_equal("find act by exact name", find_act_index_by_name(act, "Laser Koala"), 1)
    check_equal("find act by lower-case name", find_act_index_by_name(act, "laser koala"), 1)
    check_equal("missing act", find_act_index_by_name(act, "Missing Act"), None)


def run_tests():
    print("Running assignment tests")
    test_format_act()
    test_stage_filtering()
    test_summary_calculations()
    test_readiness_message_boundaries()
    test_find_act_index_by_name()
    print("Tests complete")


def main():
    act = acts()
    choice = ""

    while choice != "7":
        print_menu()
        choice = input("Choose an option: ").strip()

        if choice == "1":
            display_all_acts(act)
        elif choice == "2":
            add_new_act(act)
        elif choice == "3":
            mark_act_as_confirmed(act)
        elif choice == "4":
            stage = get_non_empty_text("Enter the stage name: ")
            display_acts_for_stage(act, stage)
        elif choice == "5":
            print_summary(act)
        elif choice == "6":
            run_tests()
        elif choice == "7":
            print("Goodbye")
        else:
            print("Please choose 1, 2, 3, 4, 5, 6, or 7.")


if __name__ == "__main__":
    main()