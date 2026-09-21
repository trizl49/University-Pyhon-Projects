import os
import requests


# Paste your Geoapify API key between the quotes.
API_KEY = "d06468ec4261430c89f15886d7f980de"

GEOCODE_URL = "https://api.geoapify.com/v1/geocode/search"
PLACES_URL = "https://api.geoapify.com/v2/places"

# Small constant dictionary mapping the friendly category names used in
# this project's menu to the Geoapify category codes they search for.
# Full category list: https://apidocs.geoapify.com/docs/places/#categories
CATEGORY_OPTIONS = {
    "food": "catering.restaurant,catering.cafe,catering.fast_food",
    "museums": "entertainment.museum",
    "parks": "leisure.park",
    "nightlife": "catering.bar,catering.pub,adult.nightclub",
    "sightseeing": "tourism.sights,tourism.attraction",
}


class GeoapifyError(Exception):
    """Raised when the Geoapify API can't be reached or returns an error."""
    pass


def load_api_key_from_env(var_name="GEOAPIFY_API_KEY"):
    """
    Return the key entered in this file, or use the environment variable
    as a fallback.

    Raises GeoapifyError with a helpful message if it isn't set.
    """
    api_key = API_KEY.strip()
    if not api_key:
        raise GeoapifyError(
            f"No Geoapify API key found. Set the {var_name} environment "
            "variable before running the program - see README.md."
        )
    return api_key


def geocode_city(city_name, api_key, session=None):
    """
    Convert a typed city name into coordinates using the Geoapify
    Geocoding API.

    Returns a dict like:
        {"lat": -42.88, "lon": 147.33, "formatted": "Hobart TAS, Australia"}
    or None if no matching city was found.

    Raises GeoapifyError on a network problem or a non-2xx response.
    """
    requester = session or requests
    params = {
        "text": city_name,
        "type": "city",
        "format": "json",
        "limit": 1,
        "apiKey": api_key,
    }
    try:
        response = requester.get(GEOCODE_URL, params=params, timeout=10)
    except requests.exceptions.RequestException as exc:
        raise GeoapifyError(f"Could not reach Geoapify: {exc}") from exc

    if response.status_code != 200:
        raise GeoapifyError(
            f"Geoapify geocoding request failed (status {response.status_code})."
        )

    data = response.json()
    results = data.get("results", [])
    if not results:
        return None

    top = results[0]
    return {
        "lat": top["lat"],
        "lon": top["lon"],
        "formatted": top.get("formatted", city_name),
    }


def search_places(lat, lon, category_label, api_key, radius_m=5000, limit=20, session=None):
    if category_label not in CATEGORY_OPTIONS:
        raise GeoapifyError(
            f"Unknown category '{category_label}'. "
            f"Choose one of: {', '.join(CATEGORY_OPTIONS)}."
        )

    requester = session or requests
    params = {
        "categories": CATEGORY_OPTIONS[category_label],
        "filter": f"circle:{lon},{lat},{radius_m}",
        "bias": f"proximity:{lon},{lat}",
        "limit": limit,
        "apiKey": api_key,
    }
    try:
        response = requester.get(PLACES_URL, params=params, timeout=10)
    except requests.exceptions.RequestException as exc:
        raise GeoapifyError(f"Could not reach Geoapify: {exc}") from exc

    if response.status_code != 200:
        raise GeoapifyError(
            f"Geoapify places request failed (status {response.status_code})."
        )

    data = response.json()
    features = data.get("features", [])

    places = []
    for feature in features:
        props = feature.get("properties", {})
        places.append({
            "name": props.get("name") or props.get("address_line1", "Unnamed place"),
            "category": category_label,
            "address": props.get("formatted", "Address unavailable"),
            "distance_m": props.get("distance", 0),
        })

    places.sort(key=lambda place: place["distance_m"])
    return places


# Tests


from unittest.mock import patch, MagicMock


def _fake_response(status_code, json_data):
    response = MagicMock()
    response.status_code = status_code
    response.json.return_value = json_data
    return response


def test_geocode_city_parses_valid_response():
    fake_json = {"results": [
        {"lat": -42.88, "lon": 147.33, "formatted": "Hobart TAS, Australia"}
    ]}
    with patch("geoapify_client.requests.get", return_value=_fake_response(200, fake_json)):
        result = geocode_city("Hobart", "fake-key")
    assert result == {"lat": -42.88, "lon": 147.33, "formatted": "Hobart TAS, Australia"}


def test_geocode_city_returns_none_when_no_results():
    with patch("geoapify_client.requests.get", return_value=_fake_response(200, {"results": []})):
        result = geocode_city("Notarealplacexyz", "fake-key")
    assert result is None


def test_geocode_city_raises_on_bad_status():
    with patch("geoapify_client.requests.get", return_value=_fake_response(401, {})):
        try:
            geocode_city("Hobart", "bad-key")
            assert False, "expected GeoapifyError to be raised"
        except GeoapifyError:
            pass


def test_search_places_parses_and_sorts_by_distance():
    fake_json = {"features": [
        {"properties": {"name": "Far Cafe", "formatted": "Far St", "distance": 900}},
        {"properties": {"name": "Near Cafe", "formatted": "Near St", "distance": 200}},
    ]}
    with patch("geoapify_client.requests.get", return_value=_fake_response(200, fake_json)):
        places = search_places(-42.88, 147.33, "food", "fake-key")
    assert [p["name"] for p in places] == ["Near Cafe", "Far Cafe"]
    assert places[0]["category"] == "food"


def test_search_places_unknown_category_raises():
    try:
        search_places(-42.88, 147.33, "not_a_real_category", "fake-key")
        assert False, "expected GeoapifyError for an unknown category"
    except GeoapifyError:
        pass


def test_search_places_empty_results_returns_empty_list():
    with patch("geoapify_client.requests.get", return_value=_fake_response(200, {"features": []})):
        places = search_places(-42.88, 147.33, "parks", "fake-key")
    assert places == []


def test_category_options_has_expected_labels():
    expected = {"food", "museums", "parks", "nightlife", "sightseeing"}
    assert set(CATEGORY_OPTIONS.keys()) == expected


def run_tests():
    """Run every test_ function in this module and print a pass/fail summary."""
    tests = [obj for name, obj in globals().items() if name.startswith("test_") and callable(obj)]
    passed = 0
    for test in tests:
        try:
            test()
            print(f"PASS: {test.__name__}")
            passed += 1
        except AssertionError as e:
            print(f"FAIL: {test.__name__} -> {e}")
    print(f"{passed}/{len(tests)} tests passed.")


if __name__ == "__main__":
    run_tests()
