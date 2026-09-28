import csv
import os

FAVOURITES_FILE = "favourites.csv"

def save_favourite(place, filename=FAVOURITES_FILE):
    favourites = load_favourites(filename)

    for saved_place in favourites:
        if saved_place["name"] == place["name"] and saved_place["address"] == place["address"]:
            return False

    file_exists = os.path.exists(filename)

    with open(filename, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(["name", "address", "distance"])
        writer.writerow([place["name"], place["address"], place["distance"]])

    return True


def load_favourites(filename=FAVOURITES_FILE):
    favourites = []

    if not os.path.exists(filename):
        return favourites

    with open(filename, "r", newline="", encoding="utf-8") as file:
        reader = csv.reader(file)
        next(reader, None)

        for row in reader:
            if len(row) >= 3:
                place = {
                    "name": row[0],
                    "address": row[1],
                    "distance": row[2]
                }
                favourites.append(place)

    return favourites


def view_saved_locations():
    favourites = load_favourites()

    if len(favourites) == 0:
        print("No saved locations.")
        return

    print("Saved locations:")
    for i, place in enumerate(favourites, start=1):
        print(str(i) + ". " + place["name"] + " - " + place["address"] + " (" + str(place["distance"]) + " m)")