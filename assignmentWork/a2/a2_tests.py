import a2_api_data
import a2_favourites
from a2_api_data import Place

TEST_FILE = "test_favourites.csv"


def check(actual, expected, description: str) -> bool:
    if actual == expected:
        print("PASS:", description)
        return True

    print("FAIL:", description, "| expected", expected, "but got", actual)
    return False


def test_category_options() -> list[bool]:
    results = []
    for category in ["food", "parks", "nightlife", "sightseeing"]:
        results.append(check(category in a2_api_data.CATEGORY_OPTIONS, True, "category exists: " + category))
    return results


def test_add_favourite() -> list[bool]:
    favourites: list[Place] = []
    cafe = Place("Cafe", "123 Main St", 400)
    same_cafe = Place("Cafe", "123 Main St", 400)
    other_cafe = Place("Cafe", "99 Other St", 800)

    results = []
    results.append(check(a2_favourites.add_favourite(favourites, cafe), True, "add new favourite"))
    results.append(check(a2_favourites.add_favourite(favourites, same_cafe), False, "reject duplicate favourite"))
    results.append(check(a2_favourites.add_favourite(favourites, other_cafe), True, "same name, different address is allowed"))
    results.append(check(len(favourites), 2, "list has 2 favourites"))
    return results


def test_save_and_load_favourites() -> list[bool]:
    favourites = [
        Place("Cafe", "123 Main St", 400),
        Place("Park, North", "5 Green Rd", 1200)
    ]

    a2_favourites.save_favourites(TEST_FILE, favourites)
    loaded = a2_favourites.load_favourites(TEST_FILE)

    results = []
    results.append(check(len(loaded), 2, "loaded 2 favourites"))
    results.append(check(loaded, favourites, "loaded favourites match saved favourites"))
    results.append(check(loaded[1].name, "Park, North", "commas in names survive saving"))
    results.append(check(loaded[0].distance, 400, "distance is loaded as an int"))

    return results


def test_load_missing_file() -> list[bool]:
    loaded = a2_favourites.load_favourites("no_such_file.csv")
    return [check(loaded, [], "missing file gives empty list")]


def test_load_skips_invalid_rows() -> list[bool]:
    with open(TEST_FILE, "w", newline="") as file:
        file.write("name,address,distance\n")
        file.write("Cafe,123 Main St,400\n")
        file.write("Bad Place,1 Nowhere St,not_a_number\n")

    loaded = a2_favourites.load_favourites(TEST_FILE)

    results = []
    results.append(check(len(loaded), 1, "invalid row is skipped"))
    results.append(check(loaded[0].name, "Cafe", "valid row is kept"))

    return results


def run_all_tests() -> None:
    results: list[bool] = []
    results += test_category_options()
    results += test_add_favourite()
    results += test_save_and_load_favourites()
    results += test_load_missing_file()
    results += test_load_skips_invalid_rows()

    passed = results.count(True)
    print(f"{passed} of {len(results)} checks passed.")


if __name__ == "__main__":
    run_all_tests()