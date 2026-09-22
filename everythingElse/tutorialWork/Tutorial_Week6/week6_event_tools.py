from dataclasses import dataclass


@dataclass
class Event:
    name: str
    location: str
    expected_attendees: int
    has_catering: bool


def count_catered_events(events):
    # Count how many events include catering.
    count = 0

    for event in events:
        if event.has_catering:
            count = count + 1

    return count


def find_events_at_location(events, location):
    # Find all events held at the selected location.
    matches = []

    for event in events:
        if event.location == location:
            matches.append(event)

    return matches


def total_expected_attendees(events):
    # Add up the expected attendees for all events.
    total = 0

    for event in events:
        total = total + event.expected_attendees

    return total


def format_event(event):
    # Build one readable line of text for an event.
    catering_text = "no catering"

    if event.has_catering:
        catering_text = "catering provided"

    return event.name + " at " + event.location + " (" + catering_text + ")"


def is_large_event(event, threshold):
    # Decide whether an event is large enough to meet the threshold.
    return event.expected_attendees >= threshold


def sample_events():
    # Provide shared sample data for tests and menu experiments.
    return [
        Event("Python Help Desk", "Lab 2", 18, False),
        Event("Project Planning Session", "Room 104", 32, True),
        Event("Revision Workshop", "Lab 2", 25, True),
        Event("Industry Talk", "Auditorium", 80, True),
        Event("Quiet Study Group", "Library", 12, False)
    ]


## TEST CODE ##

def check_equal(description, actual, expected):
    # Print whether one actual value matches one expected value.
    if actual == expected:
        print("PASS", description)
    else:
        print("FAIL", description, "expected", expected, "got", actual)


def test_count_catered_events():
    # Test the catered event count.
    events = sample_events()
    check_equal("count catered events", count_catered_events(events), 3)

    no_events = []
    check_equal("count catered events in empty list", count_catered_events(no_events), 0)

    no_catering_events = [
        Event("Quiet Study", "Library", 8, False),
        Event("Drop-in Help", "Lab 1", 12, False)
    ]
    check_equal(
        "count catered events when none have catering",
        count_catered_events(no_catering_events),
        0
    )


def test_find_events_at_location():
    # Test finding events by location.
    events = sample_events()
    matches = find_events_at_location(events, "Lab 2")
    check_equal("find Lab 2 events", len(matches), 2)

    no_matches = find_events_at_location(events, "Pool")
    check_equal("find events at missing location", len(no_matches), 0)


def test_total_expected_attendees():
    # Test the total expected attendee calculation.
    events = sample_events()
    check_equal("total expected attendees", total_expected_attendees(events), 167)

    one_event = [Event("Study Session", "Library", 10, False)]
    check_equal("total expected attendees for one event", total_expected_attendees(one_event), 10)


def test_format_event():
    # Test formatting one event for display.
    event = Event("Revision Workshop", "Lab 2", 25, True)
    check_equal(
        "format catered event",
        format_event(event),
        "Revision Workshop at Lab 2 (catering provided)"
    )

    no_catering_event = Event("Quiet Study Group", "Library", 12, False)
    check_equal(
        "format no-catering event",
        format_event(no_catering_event),
        "Quiet Study Group at Library (no catering)"
    )


def test_is_large_event():
    # Test whether an event meets a size threshold.
    event = Event("Industry Talk", "Auditorium", 80, True)
    check_equal("large event at threshold", is_large_event(event, 80), True)
    check_equal("small event below threshold", is_large_event(event, 79), False)


def test_sample_events():
    # Test that the shared sample data has the expected size.
    events = sample_events()
    check_equal("sample event count", len(events), 5)
    check_equal("sample first event location", events[0].location, "Lab 2")


def run_tests():
    # Run all event_tools tests.
    test_count_catered_events()
    test_find_events_at_location()
    test_total_expected_attendees()
    test_format_event()
    test_is_large_event()
    test_sample_events()


# run_tests()