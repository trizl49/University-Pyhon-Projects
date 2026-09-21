import geoapify_client
import places_data


def get_nonempty_input(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Please enter something - it can't be blank.")


def choose_category():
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
