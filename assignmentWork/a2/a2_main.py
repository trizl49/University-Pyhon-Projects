import csv
import requests
import a2_api_data as api
import a2_tests as test

# locations = []

def print_menu():
    print()
    print("1. Search Location")
    print("2. Saved Locations")
    print("3. Run Tests")
    print("4. Quit")


def search_location():
    city_name = input("Enter a city: ")
    catagory = input("Select a catagory (food/parks/nightlife/sightseeing): ")

    try:
        lat, lon = api.city_to_coordinates(city_name)
        results = api.search_city(lat, lon, catagory)

        for place in results:
            props = place.get("properties", {})
            print(props.get("name", "Unnamed"), "-", props.get("formatted", ""))

    except requests.exceptions.RequestException as e:
        print(f"API error: {e}")
    except ValueError as e:
        print(e)


def main():
    choice = ""

    while choice != "4":
        print_menu()
        choice = input("Choose an option: ")

        if choice == "1":
            search_location()
        elif choice == "2":
            load_saved_favourites(locations)
        elif choice == "3":
            run_tests()
        elif choice == "4":
            print("Goodbye")
        else:
            print("Please choose 1, 2, 3, or 4")


main()