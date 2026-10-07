import requests
from dataclasses import dataclass

GEOCODE_URL = "https://api.geoapify.com/v1/geocode/search"
PLACES_URL = "https://api.geoapify.com/v2/places"


CATEGORY_OPTIONS = {
    "food": "catering.restaurant,catering.cafe,catering.fast_food",
    "parks": "leisure.park",
    "nightlife": "catering.bar,catering.taproom,catering.pub,adult.nightclub,adult.casino",
    "sightseeing": "tourism.attraction,tourism.sights,building.tourism"
}


@dataclass
class Place:
    name: str
    address: str
    distance: int


@dataclass
class CityLocation:
    label: str
    lat: float
    lon: float


def search_city_locations(city_name: str, limit: int = 5) -> list[CityLocation]:
    params = {
        "text": city_name,
        "type": "city",
        "format": "json",
        "limit": limit,
        "apiKey": API_KEY
    }

    response = requests.get(GEOCODE_URL, params=params)
    response.raise_for_status()
    data = response.json()

    results = data.get("results")
    if not results:
        raise ValueError("No results found for city: " + city_name)

    locations: list[CityLocation] = []
    for result in results:
        label = result.get("formatted") or result.get("name") or city_name
        locations.append(CityLocation(label, float(result["lat"]), float(result["lon"])))

    return locations


def city_to_coordinates(city_name: str) -> tuple[float, float]:
    first_location = search_city_locations(city_name, limit=1)[0]
    return first_location.lat, first_location.lon


def search_city(lat: float, lon: float, category: str, radius_m: int = 5000, limit: int = 10) -> list[Place]:
    params = {
        "categories": CATEGORY_OPTIONS.get(category, category),
        "filter": "circle:" + str(lon) + "," + str(lat) + "," + str(radius_m),
        "bias": "proximity:" + str(lon) + "," + str(lat),
        "limit": limit,
        "apiKey": API_KEY
    }

    response = requests.get(PLACES_URL, params=params)

    response.raise_for_status()
    data = response.json()
    features = data.get("features", [])

    places: list[Place] = []
    for feature in features:
        props = feature.get("properties", {})
        place = Place(
            props.get("name", "Unnamed place"),
            props.get("formatted", "Address unavailable"),
            int(props.get("distance", 0))
        )
        
        places.append(place)

    return places
















API_KEY = "c7e097cee29e4da3b032af1c0c243dd0"