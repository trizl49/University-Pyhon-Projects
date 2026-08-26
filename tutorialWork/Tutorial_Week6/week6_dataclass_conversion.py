# Add the Event dataclass here.
# It should have these fields:
# name: str
# location: str
# expected_attendees: int
# has_catering: bool

from dataclasses import dataclass

@dataclass
class Event:
    name: str
    location: str
    expected_attendees: int
    has_catering: bool

def main():

    events = [
        Event("Python Help Desk", "Lab 2", 18, False),
        Event("Project Planning Session", "Room 104", 32, True),
    ]

    for event in events:
        print(event.name, "in", event.location)

    # Store and display a small list of campus events.
    # events = [
    #     {
    #         "name": "Python Help Desk",
    #         "location": "Lab 2",
    #         "expected_attendees": 18,
    #         "has_catering": False
    #     },
    #     {
    #         "name": "Project Planning Session",
    #         "location": "Room 104",
    #         "expected_attendees": 32,
    #         "has_catering": True
    #     }
    # ]

    # for event in events:
    #     print(event["name"], "in", event["location"])

main()