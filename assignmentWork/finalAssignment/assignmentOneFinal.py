from dataclasses import dataclass

@dataclass
class Act:
    name: str
    stage: str
    category: str
    minutes: int
    confirmed: bool


def acts():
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


def format_act(act):
    status_text = "confirmed" if act.confirmed else "unconfirmed"
    return (
        act.name
        + " | Stage: " + act.stage
        + " | Category: " + act.category
        + " | " + str(act.minutes) + " minutes"
        + " | " + status_text
    )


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

main()