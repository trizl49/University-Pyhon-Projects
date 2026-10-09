### AI USAGE

## Date and Model
22/09/2026 Claude Sonnet 5 (medium):

## Prompt
{
    import requests
    from dataclasses import dataclass


    GEOCODE_URL = "https://api.geoapify.com/v1/geocode/search"
    PLACES_URL = "https://api.geoapify.com/v2/places"

    API_KEY = ""

    CATAGORY_OPTIONS = {
        "food": "catering.restaurant,catering.cafe,catering.fast_food",
        "parks": "leisure.park",
        "nightlife": "catering.bar,catering.taproom,catering.pub,adult.nightclub,adult.casino",
        "sightseeing": "tourism.attraction,tourism.sights,building.tourism"
    }


    def city_to_coordinates (city_name):
        params = {
            "text": city_name,
            "type": "city",
            "format": "json",
            "limit": 1,
            "apikey": API_KEY
    }


    def search_city(lat, lon, category, radius_m=5000, limit=10):
        params = {
            "categories": CATEGORY_OPTIONS.get(category, category),
            "filter": "circle:" + str(lon) + "," + str(lat) + "," + str(radius_m),
            "limit": limit,
            "apiKey": API_KEY
        }

        places = []


    using this as a starter how do I request the long and lat from the api
    https://apidocs.geoapify.com/docs/places/
    https://apidocs.geoapify.com/docs/geocoding/forward-geocoding/
}


## Edited AI usage

I then took the updated outputs of the functions and imported it into my main to run as a menu, displaying all results and distances ect.



### AI Usage

## Date and Model
06/10/2026 Claude Sonnet 5 (medium):

## Prompt
{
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


In the real world there are multiple Hobarts, can you make it so I can choose which one i mean if I just type Hobart in?
https://apidocs.geoapify.com/docs/places/
https://apidocs.geoapify.com/docs/geocoding/forward-geocoding/
}


## Edited AI usage

I kept this code as is and made a new menu system, displaying the fetched cities and gave it a 1-X count with all the names of the cities. Pressing the number fetches chosen results for that city