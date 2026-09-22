import csv
import os

import requests

import a2_api_data as api

FAVOURITES_FILE = "favourites.csv"


def print_menu():
    print()
    print("1. Search Location")
    print("2. Saved Locations")
    print("3. Run Tests")
    print("4. Quit")


def get_valid_category():
    categories = list(api.CATEGORY_OPTIONS.keys())

    while True:
        print("Categories: food, parks, nightlife, sightseeing")
        category = input("Select a category: ").strip().lower()

        if category in categories:
            return category

        print("Please choose one of: food, parks, nightlife, sightseeing")


def search_location():
    city_name = input("Enter a city: ").strip()
    category = get_valid_category()

    try:
        lat, lon = api.city_to_coordinates(city_name)
        results = api.search_city(lat, lon, category)

        if not results:
            print("No places found near that city.")
            return

        print("\nPlaces near", city_name)
        for i, place in enumerate(results, start=1):
            print(str(i) + ". " + place["name"] + " - " + place["address"] + " (" + str(place["distance"]) + " m)")

        save_choice = input("Save one to favourites? Enter number or press Enter to skip: ").strip()
        if save_choice == "":
            return

        if save_choice.isdigit():
            index = int(save_choice) - 1
            if 0 <= index < len(results):
                place = results[index]
                saved = save_favourite(place)
                if saved:
                    print("Saved: " + place["name"])
                else:
                    print(place["name"] + " is already in favourites.")

    except requests.exceptions.RequestException as error:
        print("API error: " + str(error))
    except ValueError as error:
        print(error)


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

    print("\nSaved locations:")
    for i, place in enumerate(favourites, start=1):
        print(str(i) + ". " + place["name"] + " - " + place["address"] + " (" + str(place["distance"]) + " m)")


def run_tests():
    import a2_tests
    a2_tests.run_all_tests()


def main():
    choice = ""

    while choice != "4":
        print_menu()
        choice = input("Choose an option: ")

        if choice == "1":
            search_location()
        elif choice == "2":
            view_saved_locations()
        elif choice == "3":
            run_tests()
        elif choice == "4":
            print("Goodbye")
        else:
            print("Please choose 1, 2, 3, or 4")


if __name__ == "__main__":
    main()