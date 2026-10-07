import a2_api_data as api
import a2_favourites as favs
from a2_api_data import Place


def print_menu() -> None:
    print()
    print("1. Search Location")
    print("2. Saved Locations")
    print("3. Run Tests")
    print("4. Quit")


def get_valid_category() -> str:
    categories = list(api.CATEGORY_OPTIONS.keys())

    while True:
        print("Categories: food, parks, nightlife, sightseeing")
        category = input("Select a category: ")

        if category in categories:
            return category

        print("Please choose one of: food, parks, nightlife, sightseeing")


def choose_city_location(city_name: str) -> api.CityLocation:
    locations = api.search_city_locations(city_name)

    if len(locations) == 1:
        return locations[0]

    print("I found multiple places called " + city_name + ":")
    for i in range(len(locations)):
        print(str(i + 1) + ". " + locations[i].label)

    while True:
        choice = input("Choose one of the numbers above: ")

        if choice.isdigit():
            index = int(choice) - 1

            if 0 <= index < len(locations):
                return locations[index]

        print("Please choose a valid number from the list.")


def search_location(favourites: list[Place]) -> None:
    city_name = input("Enter a city: ")
    category = get_valid_category()

    try:
        location = choose_city_location(city_name)
        results = api.search_city(location.lat, location.lon, category)
    except ValueError as error:
        print(error)
        return

    if not results:
        print("No places found near that city.")
        return

    print("Places near", location.label)
    for i in range(len(results)):
        place = results[i]
        print(str(i + 1) + ". " + place.name + " - " + place.address + " (" + str(place.distance) + " m)")

    save_choice = input("Save one to favourites? Enter number or press Enter to skip: ")

    if save_choice.isdigit():
        index = int(save_choice) - 1

        if 0 <= index < len(results):
            place = results[index]

            if favs.add_favourite(favourites, place):
                favs.save_favourites(favs.FAVOURITES_FILE, favourites)
                print("Saved: " + place.name)
            else:
                print(place.name + " is already in favourites.")


def run_tests() -> None:
    import a2_tests
    a2_tests.run_all_tests()


def main() -> None:
    favourites = favs.load_favourites(favs.FAVOURITES_FILE)
    choice = ""

    while choice != "4":
        print_menu()
        choice = input("Choose an option: ")

        if choice == "1":
            search_location(favourites)
        elif choice == "2":
            favs.view_saved_locations(favourites)
        elif choice == "3":
            run_tests()
        elif choice == "4":
            print("Goodbye")
        else:
            print("Please choose 1, 2, 3, or 4")


if __name__ == "__main__":
    main()