# Design Document - Assignment 2

> A note on how this document was put together: the assignment brief
> only allows GenAI to help you brainstorm project ideas/scope, and
> says "you must make the final choice yourself and write your own
> design document." So the sections below marked **[STUDENT TO
> COMPLETE]** are left as guided templates, not finished text - fill
> them in with your own reasoning once you've built (or started
> building) the project, and delete this note before submitting.

## 1) Project title, user, and problem

**Project title:** [STUDENT TO COMPLETE - a few options to consider,
purely as brainstorming: "Nearby: A Terminal Places Finder",
"QuickSpots", "CityScout CLI". Pick one and make it your own, or use
none of these.]

**Users:** Travellers and residents who are trying to find more
activities and locations to do within their city or another city.

**Problem statement:** Finding food spots and tourist attractions on
Google Maps mobile is difficult to do on the go - navigating between
map pins or a sidebar takes a long time in dense cities. This Python
program shows the locations around the user in a simple list view,
using the API's own description of each location.

## 2) Scope

**Core features:**
- Accept a city name (or coordinates) from the user
- Let the user choose an activity category (food, museums, parks,
  nightlife, sightseeing)
- Query the Geoapify Geocoding and Places APIs with these inputs
- Parse the JSON/GeoJSON response into a simple internal data
  structure (a list of place dictionaries)
- Print results to the terminal, sorted by distance, with basic
  formatting and a result limit
- Handle basic input and network errors without crashing (invalid
  city, no results, API failure, missing API key)
- Let the user save favourites to a `.csv` file and review them later

**Optional extension:** [STUDENT TO COMPLETE - pick one and justify it
in a sentence or two. Some options to compare, purely as brainstorming
since comparing scopes is explicitly allowed:
- filter results by a maximum walking distance/time, using the
  Geoapify Routing API for a real travel time rather than straight-line
  distance
- let the user search by their current coordinates (skip geocoding)
  as well as by city name
- a simple "day plan" extension: pick a handful of results across
  categories and print them as a mini itinerary
- track how many times each favourite has been viewed/re-saved]

## 3) Program structure

**Structure diagram:** draw this in the same style as Assignment 1 -
boxes for `main()` and each function, arrows for calls between them.
The scaffold code already fixes the shape of these calls, so this is
really a transcription exercise, not a redesign:

```
main.py
  main_menu()
    -> geoapify_client.load_api_key_from_env()
    -> print_menu()
    -> search_flow(api_key)
         -> get_nonempty_input()                (city name)
         -> geoapify_client.geocode_city()
         -> choose_category()
         -> geoapify_client.search_places()
         -> places_data.save_favourite()        (if the user chooses to save)
    -> view_favourites_flow()
         -> places_data.load_favourites()
    -> a2_tests.run_all_tests()                  (option 3 on the menu)

a2_tests.py
  run_all_tests() -> collect_tests() -> each test_ function in
  geoapify_client, places_data, main
```

[STUDENT TO COMPLETE: once you've actually written the bodies of
choose_category(), search_flow(), view_favourites_flow(), and
main_menu(), check this diagram still matches your real code - add any
helper functions you introduce along the way, and turn this text
sketch into an actual box-and-arrow diagram for submission.]

**Important data structures:**

A single place is a dictionary:
```python
{
    "name": "Room for a Pony",
    "category": "food",
    "address": "12 Elizabeth St, Hobart",
    "distance_m": 350
}
```
Search results are not stored between runs; only places the user
chooses to keep are written to `favourites.csv`. The allowed activity
categories are a small constant dictionary (`CATEGORY_OPTIONS` in
`geoapify_client.py`): food, museums, parks, nightlife, and
sightseeing - each mapped to the matching Geoapify category codes.

**Files:**

| File | Purpose |
|---|---|
| `main.py` | Handles the menu, user input, and overall program flow |
| `geoapify_client.py` | Talks to the Geoapify Geocoding and Places APIs (built with GenAI assistance - see `GENAI_DISCLOSURE.md`) |
| `places_data.py` | Saves and loads favourite places to/from `favourites.csv` |
| `a2_tests.py` | Central test runner |

**External services:**
- Geoapify Geocoding API - converts a typed city name into
  latitude/longitude (`api.geoapify.com/v1/geocode/search`)
- Geoapify Places API - finds nearby places by category
  (`api.geoapify.com/v2/places`); see
  [geoapify.com/places-api](https://www.geoapify.com/places-api/)

## 4) Planned test cases

[STUDENT TO COMPLETE: the brief asks for at least five test cases
covering normal, boundary, and error/unusual cases. The first two rows
below are already implemented (they're part of the permitted
geoapify_client.py module) - use them as a model for the format, then
add at least three more of your own for main.py/places_data.py once
you know what those functions need to handle. Boundary examples to
consider: an empty favourites file, zero search results, a city name
that matches more than one place; error examples: no internet
connection, an invalid/missing API key, non-numeric menu input.]

| # | Feature | Type | Input | Expected result |
|---|---|---|---|---|
| 1 | `geocode_city` | Normal | A real city name, e.g. "Hobart" | Returns a dict with lat, lon, formatted address |
| 2 | `geocode_city` | Error/unusual | A nonsense city name | Returns `None` rather than crashing |
| 3 | [STUDENT TO COMPLETE] | Normal | | |
| 4 | [STUDENT TO COMPLETE] | Boundary | | |
| 5 | [STUDENT TO COMPLETE] | Error/unusual | | |

## 5) Risks and responses

[STUDENT TO COMPLETE: the brief asks for key risks and how you'll
reduce them. One is filled in as an example - add at least two more
that are specific to your own build, e.g. around the optional
extension, CSV file handling, or your own time availability.]

| Risk | Likelihood/impact | How I'll reduce it |
|---|---|---|
| Geoapify free-tier limit (3,000 requests/day) is reached during testing/demo | Low likelihood, medium impact | Mock the API in automated tests (already done in `geoapify_client.py`) so testing doesn't use real quota; only call the live API when manually checking the program works |
| [STUDENT TO COMPLETE] | | |
| [STUDENT TO COMPLETE] | | |

## 6) Development plan (Weeks 10-13)

[STUDENT TO COMPLETE: turn this into a realistic plan for your own
time. The rows below map to the assignment's fixed milestones - fill
in what you specifically intend to have done by each point.]

| Week | Milestone | What I plan to complete |
|---|---|---|
| 10 | Design document + viva | [STUDENT TO COMPLETE] |
| 11 | - | [STUDENT TO COMPLETE - likely: finish main.py and places_data.py, write their tests] |
| 12 | Live presentation (~80% complete) | [STUDENT TO COMPLETE] |
| 13 | Final submission (Fri 9 Oct, 11:55pm) | [STUDENT TO COMPLETE - final testing, README, report, GENAI_DISCLOSURE.md] |

## 7) GenAI disclosure

See `GENAI_DISCLOSURE.md` for the full disclosure. In summary:
`geoapify_client.py` was built with GenAI assistance under the
assignment's one-permitted-module rule; project scope was
[STUDENT TO COMPLETE: state whether/how you used GenAI to help choose
this project]; everything else in this document and the rest of the
program is my own work.
