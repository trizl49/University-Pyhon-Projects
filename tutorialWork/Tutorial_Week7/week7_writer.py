import csv
from dataclasses import dataclass


@dataclass
class RaceInfo:
    rider: str
    time: int
    track_length: int


def samples() -> list[RaceInfo]:
    return [
        RaceInfo("Garry", 58, 100),
        RaceInfo("Fred", 49, 100),
        RaceInfo("Bob", 67, 100)
    ]


def write_race_info(filename: str, info: list[RaceInfo]) -> None:
    with open(filename, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["rider", "time", "track_length"])
        writer.writeheader()
        
        for race in info:
            writer.writerow({"rider": race.rider, "time": race.time, "track_length": race.track_length})


def main() -> None:
    filename: str = "race_time.csv"
    info: list[RaceInfo] = samples()
    write_race_info(filename, info)


main()

    