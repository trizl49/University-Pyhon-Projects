import requests

GEOCODE_URL = "https://api.geoapify.com/v1/geocode/search"
PLACES_URL = "https://api.geoapify.com/v2/places"
API_KEY = ""

CATAGORY_OPTIONS = {
    "food": "catering.restaurant,catering.cafe,catering.fast_food",
    "parks": "leisure.park",
    "nightlife": "catering.bar,catering.taproom,catering.pub,adult.nightclub,adult.casino",
    "sightseeing": "tourism.attraction,tourism.sights,building.tourism"
}


def city_to_coordinates(city_name):
    params = {
        "text": city_name,
        "type": "city",
        "format": "json",
        "limit": 1,
        "apiKey": API_KEY
    }
    response = requests.get(GEOCODE_URL, params=params)
    response.raise_for_status()
    data = response.json()

    results = data.get("results")
    if not results:
        raise ValueError(f"No results found for city: {city_name}")

    return results[0]["lat"], results[0]["lon"]


def search_city(lat, lon, catagory, radius_m=5000, limit=10):
    params = {
        "categories": CATAGORY_OPTIONS.get(catagory, catagory),
        "filter": f"circle:{lon},{lat},{radius_m}",
        "limit": limit,
        "apiKey": API_KEY
    }
    response = requests.get(PLACES_URL, params=params)
    response.raise_for_status()
    data = response.json()
    return data.get("features", [])