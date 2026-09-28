import a2_api_data
import a2_favourites
from a2_api_data import Place


def test_category_options():
    assert "food" in a2_api_data.CATEGORY_OPTIONS
    assert "parks" in a2_api_data.CATEGORY_OPTIONS
    assert "nightlife" in a2_api_data.CATEGORY_OPTIONS
    assert "sightseeing" in a2_api_data.CATEGORY_OPTIONS


def test_city_to_coordinates():
    lat, lon = a2_api_data.city_to_coordinates("Melbourne")
    assert -90 <= float(lat) <= 90
    assert -180 <= float(lon) <= 180


def test_search_city():
    lat, lon = a2_api_data.city_to_coordinates("Melbourne")
    results = a2_api_data.search_city(lat, lon, "food", limit=3)

    assert isinstance(results, list)
    assert len(results) > 0

    first_place = results[0]
    assert isinstance(first_place, Place)
    assert first_place.name != ""
    assert first_place.address != ""
    assert isinstance(first_place.distance, int)


def test_add_favourite():
    favourites = []
    place = Place("Cafe", "123 Main St", 400)
    same_place = Place("Cafe", "123 Main St", 400)
    other_address = Place("Cafe", "99 Other St", 800)

    assert a2_favourites.add_favourite(favourites, place) is True
    assert a2_favourites.add_favourite(favourites, same_place) is False
    assert a2_favourites.add_favourite(favourites, other_address) is True
    assert len(favourites) == 2


def test_save_favourites():
    filename = "test_favourites.csv"
    favourites = [
        Place("Cafe", "123 Main St", 400),
        Place("Park, North", "5 Green Rd", 1200)
    ]

    a2_favourites.save_favourites(filename, favourites)

    saved = a2_favourites.load_favourites(filename)
    assert len(saved) == 2
    assert saved[0].name == "Cafe"
    assert saved[1].name == "Park, North"
    assert saved[1].distance == 1200


def test_load_favourites():
    filename = "test_favourites.csv"

    empty_favourites = a2_favourites.load_favourites("no_such_file.csv")
    assert empty_favourites == []

    a2_favourites.save_favourites(filename, [Place("Park", "456 Side St", 200)])

    loaded = a2_favourites.load_favourites(filename)
    assert len(loaded) == 1
    assert loaded[0].name == "Park"
    assert loaded[0].address == "456 Side St"
    assert loaded[0].distance == 200


def test_load_favourites_skips_invalid_rows():
    filename = "test_favourites.csv"

    with open(filename, "w", newline="") as file:
        file.write("name,address,distance\n")
        file.write("Cafe,123 Main St,400\n")
        file.write("Bad Place,1 Nowhere St,not_a_number\n")

    loaded = a2_favourites.load_favourites(filename)
    assert len(loaded) == 1
    assert loaded[0].name == "Cafe"


def run_all_tests():
    tests = [
        test_category_options,
        test_city_to_coordinates,
        test_search_city,
        test_add_favourite,
        test_save_favourites,
        test_load_favourites,
        test_load_favourites_skips_invalid_rows
    ]
    all_passed = True

    for test in tests:
        try:
            test()
            print(test.__name__ + ": PASS")
        except Exception:
            print(test.__name__ + ": FAIL")
            all_passed = False

    if all_passed:
        print("All tests passed.")
    else:
        print("Some tests failed.")


if __name__ == "__main__":
    run_all_tests()