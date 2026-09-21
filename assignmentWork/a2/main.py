"""
main.py
-------
Entry point for the KIT101 Assignment 2 "nearby places" program.
Run with:  python main.py

STATUS: this file is a STRUCTURE SCAFFOLD, not a finished program.
Only geoapify_client.py was built with GenAI assistance (the one
module the assignment brief allows). Everything below - the menu
loop, input validation, decisions, and error handling - is core
programming work you need to write and test yourself.

Suggested menu:
    1) Search for places near a city
    2) View saved favourites
    3) Run the automated tests
    4) Exit
"""

import geoapify_client
import places_data


def get_nonempty_input(prompt):
    """
    Keep asking until the user types something that isn't just blank
    or whitespace. Worked example of the validation pattern you'll
    want elsewhere (e.g. for menu choices) - don't just reuse this
    exact function everywhere, adapt the pattern.
    """
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Please enter something - it can't be blank.")


def choose_category():
    """
    TODO - implement this:
      - Show the user the categories available in
        geoapify_client.CATEGORY_OPTIONS (its keys: food, museums,
        parks, nightlife, sightseeing).
      - Loop until they enter one of those exact keys (case-insensitive
        matching would be a nice touch, but keep it simple first).
      - Return the chosen category label as a string.
    """
    categories = list(geoapify_client.CATEGORY_OPTIONS)
    print("\nChoose a category:")
    for number, category in enumerate(categories, start=1):
      print(f"{number}. {category}")

    while True:
      choice = input("Category name or number: ").strip().lower()
      if choice in categories:
        return choice
      if choice.isdigit() and 1 <= int(choice) <= len(categories):
        return categories[int(choice) - 1]
      print("Please choose one of the listed categories.")


def search_flow(api_key):
    """
    TODO - implement the main feature:
      1. Ask for a city name with get_nonempty_input(...).
      2. Call geoapify_client.geocode_city(city, api_key) inside a
         try/except that catches geoapify_client.GeoapifyError and
         prints a friendly message instead of crashing.
      3. If geocode_city returns None, tell the user the city wasn't
         found and let them try again or return to the menu.
      4. Call choose_category() to get a category label.
      5. Call geoapify_client.search_places(lat, lon, category, api_key),
         again handling GeoapifyError. Handle an empty list too (no
         places found nearby) - that's a normal, not an error, case.
      6. Print the results as a numbered list: name, address, distance.
         (search_places already sorts by distance for you.)
      7. Ask if the user wants to save any of the results, and if so,
         call places_data.save_favourite(place) for the chosen one(s).
    """
    city = get_nonempty_input("City name: ")
    try:
      location = geoapify_client.geocode_city(city, api_key)
    except geoapify_client.GeoapifyError as error:
      print(f"Search failed: {error}")
      return

    if location is None:
      print(f"No city called '{city}' was found.")
      return

    category = choose_category()
    try:
      places = geoapify_client.search_places(
        location["lat"], location["lon"], category, api_key
      )
    except geoapify_client.GeoapifyError as error:
      print(f"Search failed: {error}")
      return

    if not places:
      print("No places were found nearby.")
      return

    print(f"\n{category.title()} near {location['formatted']}:")
    for number, place in enumerate(places, start=1):
      print(f"{number}. {place['name']} - {place['address']} ({place['distance_m']} m)")

    while True:
      choice = input("Enter result number to save, or press Enter to return: ").strip()
      if not choice:
        return
      if choice.isdigit() and 1 <= int(choice) <= len(places):
        place = places[int(choice) - 1]
        if places_data.save_favourite(place):
          print(f"Saved '{place['name']}' to favourites.")
        else:
          print("That place is already in your favourites.")
        return
      print("Please enter a valid result number or press Enter.")


def view_favourites_flow():
    """
    TODO - implement this:
      - Call places_data.load_favourites().
      - If it's empty (no favourites saved yet, or the file doesn't
        exist), print a friendly message rather than an empty screen.
      - Otherwise print each favourite in a readable, numbered way.
    """
    favourites = places_data.load_favourites()
    if not favourites:
      print("No favourites saved yet.")
      return

    print("\n--- Saved favourites ---")
    for number, place in enumerate(favourites, start=1):
      print(f"{number}. {place['name']} [{place['category']}] - "
          f"{place['address']} ({place['distance_m']} m)")


def print_menu():
    print("\n--- Nearby Places Finder ---")
    print("1. Search for places near a city")
    print("2. View saved favourites")
    print("3. Run the automated tests")
    print("4. Exit")


def main_menu():
    """
    TODO - implement the main loop:
      - Load the API key once at startup with
        geoapify_client.load_api_key_from_env(), inside a try/except
        for GeoapifyError in case it's missing (see README.md).
      - Loop: print_menu(), read a choice, validate it, then call the
        matching function above (or, for option 3, import a2_tests
        and call a2_tests.run_all_tests()).
      - Keep looping until the user picks "Exit".
    """
    try:
      api_key = geoapify_client.load_api_key_from_env()
    except geoapify_client.GeoapifyError as error:
      api_key = None
      print(f"Warning: {error}")

    while True:
      print_menu()
      choice = input("Choose an option: ").strip()
      if choice == "1":
        if api_key is None:
          print("Searching is unavailable until GEOAPIFY_API_KEY is set.")
        else:
          search_flow(api_key)
      elif choice == "2":
        view_favourites_flow()
      elif choice == "3":
        import a2_tests
        a2_tests.run_all_tests()
      elif choice == "4":
        print("Goodbye.")
        return
      else:
        print("Please enter a number from 1 to 4.")


if __name__ == "__main__":
    main_menu()
