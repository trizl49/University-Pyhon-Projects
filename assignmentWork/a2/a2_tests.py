import os

import a2_api_data
import a2_favourites


def check(actual, expected, description):
    if actual == expected:
        print("PASS:", description)
        return True

    print("FAIL:", description, "| expected", expected, "but got", actual)
    return False


def test_category_options():
    assert "food" in a2_api_data.CATEGORY_OPTIONS
    assert "parks" in a2_api_data.CATEGORY_OPTIONS
    assert "nightlife" in a2_api_data.CATEGORY_OPTIONS
    assert "sightseeing" in a2_api_data.CATEGORY_OPTIONS


def test_save_favourite():
    filename = "test_favourites.csv"
    if os.path.exists(filename):
        os.remove(filename)

    place = {
        "name": "Cafe",
        "address": "123 Main St",
        "distance": 400
    }

    assert a2_main.save_favourite(place, filename) is True
    assert a2_main.save_favourite(place, filename) is False

    saved = a2_main.load_favourites(filename)
    assert len(saved) == 1
    assert saved[0]["name"] == "Cafe"

    if os.path.exists(filename):
        os.remove(filename)


def run_all_tests():
    test_category_options()
    test_save_favourite()
    print("All tests passed.")


if __name__ == "__main__":
    run_all_tests()

if __name__ == "__main__":
    run_all_tests()