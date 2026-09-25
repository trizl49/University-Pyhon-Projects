import os

import a2_api_data
import a2_favourites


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
    assert "name" in first_place
    assert "address" in first_place
    assert "distance" in first_place


def test_save_favourite():
    filename = "test_favourites.csv"
    if os.path.exists(filename):
        os.remove(filename)

    place = {
        "name": "Cafe",
        "address": "123 Main St",
        "distance": 400
    }

    assert a2_favourites.save_favourite(place, filename) is True
    assert a2_favourites.save_favourite(place, filename) is False

    saved = a2_favourites.load_favourites(filename)
    assert len(saved) == 1
    assert saved[0]["name"] == "Cafe"

    if os.path.exists(filename):
        os.remove(filename)


def test_load_favourites():
    filename = "test_load_favourites.csv"
    if os.path.exists(filename):
        os.remove(filename)

    empty_favourites = a2_favourites.load_favourites(filename)
    assert empty_favourites == []

    place = {
        "name": "Park",
        "address": "456 Side St",
        "distance": 200
    }
    a2_favourites.save_favourite(place, filename)

    loaded = a2_favourites.load_favourites(filename)
    assert len(loaded) == 1
    assert loaded[0]["name"] == "Park"
    assert loaded[0]["address"] == "456 Side St"

    if os.path.exists(filename):
        os.remove(filename)


def run_all_tests():
    tests = [
        test_category_options,
        test_city_to_coordinates,
        test_search_city,
        test_save_favourite,
        test_load_favourites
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