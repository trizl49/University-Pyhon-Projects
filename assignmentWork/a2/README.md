# City Explorer (Assignment 2)

A command-line Python program that finds food, parks, nightlife and sightseeing spots near any city using the Geoapify Geocoding and Places APIs. Results are printed as a numbered list with address and distance, and you can save favourites to a CSV file that is reloaded on the next run.

## What you need

- Python 3.9 or newer (the code uses `list[Place]` type hints)
- An internet connection (searches and 3 of the tests call the live API)
- The `requests` package
- A free Geoapify API key

## Files

File 
`a2_main.py` | Menu, user input and display. **Run this file.**
`a2_api_data.py` | Geoapify API calls and the `Place` / `CityLocation` data classes
`a2_favourites.py` | Loading, saving, adding and viewing favourites (`favourites.csv`)
`a2_tests.py` | Test functions for the API and favourites modules
`GENAI_DISCLOSURE.md` | Record of GenAI use

Keep all `a2_*.py` files in the same folder.

## Setup

1. Open a terminal in the folder containing the files.

2. Install the dependency
   pip install requests
   

3. Get a Geoapify API key
   - Sign up for free at https://www.geoapify.com/ and create a project.
   - Copy the project's API key.

4. Give the program your key in a2_api_data
   GEPAPIFY_API_KEY = ""

## Running the program

python a2_main.py

Menu:

```
1. Search Location
2. Saved Locations
3. Run Tests
4. Quit
```

### Example session

1. Choose `1`, then type a city, e.g. `Hobart`.
2. Choose a category: `food`, `parks`, `nightlife` or `sightseeing`.
3. If several cities share the name (e.g. Hobart, Tasmania and Hobart, Indiana), pick one from the numbered list.
4. Up to 10 places are listed with address and distance in metres.
5. Enter a number to save that place to favourites, or press Enter to skip.
6. Choose `2` from the main menu at any time (including in later runs) to view saved places.

Favourites are stored in `favourites.csv` in the folder you run the program from. It is created automatically on the first save. Duplicate places (same name and address) are not added twice.

## Running the tests

Either choose option `3` from the menu, or run:

```
python a2_tests.py
```

Each test prints `PASS` or `FAIL`, followed by a summary line. Expected result on a working setup:

```
test_category_options: PASS
test_city_to_coordinates: PASS
test_search_city: PASS
test_add_favourite: PASS
test_save_favourites: PASS
No favourites file found. Starting with an empty list.
test_load_favourites: PASS
Skipping an invalid favourite row.
test_load_favourites_skips_invalid_rows: PASS
All tests passed.
```

Notes:
`test_city_to_coordinates` and `test_search_city` call the real API, so they need internet access and a valid key set in `GEOAPIFY_API_KEY`. They will report FAIL without these.
The favourites tests write a temporary `test_favourites.csv`; it can be deleted afterwards. They never touch your real `favourites.csv`.


## Acknowledgements

- Geoapify Geocoding API and Places API: https://apidocs.geoapify.com/
- `requests` library: https://requests.readthedocs.io/
- Python standard library `csv` and `dataclasses` modules
- GenAI assistance is documented in `GENAI_DISCLOSURE.md`
