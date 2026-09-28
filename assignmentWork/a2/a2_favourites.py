import csv

from a2_api_data import Place

FAVOURITES_FILE = "favourites.csv"


def load_favourites(filename: str) -> list[Place]:
    favourites: list[Place] = []

    try:
        with open(filename, "r", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                try:
                    place = Place(
                        row["name"],
                        row["address"],
                        int(row["distance"])
                    )
                    favourites.append(place)
                except (KeyError, ValueError):
                    print("Skipping an invalid favourite row.")
                    
    except FileNotFoundError:
        print("No favourites file found. Starting with an empty list.")

    return favourites


def save_favourites(filename: str, favourites: list[Place]) -> None:
    with open(filename, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["name", "address", "distance"])
        writer.writeheader()

        for place in favourites:
            writer.writerow({"name": place.name, "address": place.address, "distance": place.distance})


def add_favourite(favourites: list[Place], place: Place) -> bool:
    for saved_place in favourites:
        if saved_place.name == place.name and saved_place.address == place.address:
            return False

    favourites.append(place)
    return True


def view_saved_locations(favourites: list[Place]) -> None:
    if len(favourites) == 0:
        print("No saved locations.")
        return

    print("Saved locations:")
    for i, place in enumerate(favourites, start=1):
        print(f"{i}. {place.name} - {place.address} ({place.distance} m)")