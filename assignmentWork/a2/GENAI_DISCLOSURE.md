## AI USAGE

22/09/2026 Claude Sonnet 5 (medium):

import requests
from urllib.error import HTTPError, URLError
from urllib.request import urlopen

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




## Edited AI usage

I then took this and edited it and imported it into my main to run as a menu
