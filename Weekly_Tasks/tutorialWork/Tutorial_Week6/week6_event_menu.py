import week6_event_tools


def print_menu():
    # Display the available menu choices.
    print()
    print("Campus Events")
    print("1. List all events")
    print("2. Find events by location")
    print("3. Show total expected attendees")
    print("4. Quit")


def main():
    # Repeatedly ask the user for a menu choice.
    events = week6_event_tools.sample_events()
    choice = ""

    while choice != "4":
        print_menu()
        choice = input("Choose an option: ")

        if choice == "1":
            list_all_events(events)
        elif choice == "2":
            location = get_location()
            list_events_at_location(events, location)
        elif choice == "3":
            show_expected_attendees(events)
        elif choice == "4":
            print("Goodbye")
        else:
            print("Invalid choice")


def list_all_events(events):
    for event in events:
        print(week6_event_tools.format_event(event))


def get_location() -> str:
    loc = input("Enter the location: ")
    return loc


def list_events_at_location(events, location):
    events_at_loc = week6_event_tools.find_events_at_location(events, location)
    for event in events_at_loc:
        print(week6_event_tools.format_event(event))


def expected_attendees(events):
    exp_att = week6_event_tools.total_expected_attendees(events)
    return exp_att


def show_expected_attendees(events):
    total = expected_attendees(events)
    print("Total expected attendees:", total)


main()