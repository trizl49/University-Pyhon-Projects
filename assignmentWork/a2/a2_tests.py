import os
from unittest.mock import patch

import a2_api_data
import a2_main


def check(actual, expected, description):
    if actual == expected:
        print("PASS:", description)
        return True

    print("FAIL:", description, "| expected", expected, "but got", actual)
    return False


def test_category_options():
    passed = 0
    passed += check("food" in a2_api_data.CATEGORY_OPTIONS, True, "food category exists")
    passed += check("parks" in a2_api_data.CATEGORY_OPTIONS, True, "parks category exists")
    passed += check("nightlife" in a2_api_data.CATEGORY_OPTIONS, True, "nightlife category exists")
    passed += check("sightseeing" in a2_api_data.CATEGORY_OPTIONS, True, "sightseeing category exists")
    return passed == 4


class FakeResponse:
    def __init__(self, payload):
        self.payload = payload

    def raise_for_status(self):
        pass

    def json(self):
        return self.payload


def test_city_to_coordinates():
    fake_response = FakeResponse({
        "results": [{
            "lat": -42.88,
            "lon": 147.33
        }]
    })

    with patch("a2_api_data.requests.get", return_value=fake_response):
        result = a2_api_data.city_to_coordinates("Hobart")

    return check(result, (-42.88, 147.33), "city_to_coordinates returns a lat and lon pair")


def test_search_city():
    fake_response = FakeResponse({
        "features": [{
            "properties": {
                "name": "Salamanca Market",
                "formatted": "Salamanca Market, Hobart",
                "distance": 300
            }
        }]
    })

    with patch("a2_api_data.requests.get", return_value=fake_response):
        places = a2_api_data.search_city(-42.88, 147.33, "sightseeing")

    passed = 0
    passed += check(len(places), 1, "search_city returns one place")
    passed += check(places[0]["name"], "Salamanca Market", "place name is included")
    passed += check(places[0]["distance"], 300, "distance is kept in the result")
    return passed == 3


def test_get_valid_category():
    with patch("builtins.input", side_effect=["food"]):
        result = a2_main.get_valid_category()

    return check(result, "food", "get_valid_category accepts a valid category")


def test_save_and_load_favourites():
    filename = "test_favourites.csv"
    if os.path.exists(filename):
        os.remove(filename)

    place = {
        "name": "Cafe",
        "address": "123 Main St",
        "distance": 400
    }

    passed = 0
    passed += check(a2_main.save_favourite(place, filename), True, "first save adds the favourite")
    passed += check(a2_main.save_favourite(place, filename), False, "same favourite is not saved twice")

    saved = a2_main.load_favourites(filename)
    passed += check(len(saved), 1, "one favourite is loaded from the file")
    passed += check(saved[0]["name"], "Cafe", "saved favourite has the right name")

    if os.path.exists(filename):
        os.remove(filename)

    return passed == 4


def test_view_saved_locations():
    place = {
        "name": "Park",
        "address": "456 River Rd",
        "distance": 800
    }

    with patch("a2_main.load_favourites", return_value=[place]):
        with patch("builtins.print") as fake_print:
            a2_main.view_saved_locations()

    saved_text = ""
    for call in fake_print.call_args_list:
        if call.args:
            saved_text = saved_text + str(call.args[0])

    return check("Park" in saved_text, True, "view_saved_locations prints the saved place")


def run_all_tests():
    tests = [
        test_category_options,
        test_city_to_coordinates,
        test_search_city,
        test_get_valid_category,
        test_save_and_load_favourites,
        test_view_saved_locations,
    ]

    total = 0
    for test in tests:
        if test():
            total = total + 1

    if total == len(tests):
        print("All tests passed.")
    else:
        print("Some tests failed.")


if __name__ == "__main__":
    run_all_tests()

if __name__ == "__main__":
    run_all_tests()
