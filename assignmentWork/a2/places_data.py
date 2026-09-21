"""
places_data.py
---------------
Saves and loads the user's favourite places, matching the design
document: "places_data.py will hold ... saving and loading favourite
places." Favourites persist between runs in a CSV file, so this is
where you'll use Python's built-in csv module.

STATUS: scaffold only - you write this module and its tests.

Each favourite should be a dict matching the shape used everywhere
else in the project:
    {"name": ..., "category": ..., "address": ..., "distance_m": ...}

Suggested functions to write
-----------------------------
DEFAULT_FILE = "favourites.csv"

def save_favourite(place, filename=DEFAULT_FILE):
    Append `place` as a new row to the CSV file.
      - If the file doesn't exist yet, write a header row first
        (name, category, address, distance_m).
      - Decide what should happen if the same place is saved twice -
        is a duplicate allowed, or should you check first?

def load_favourites(filename=DEFAULT_FILE):
    Read the CSV file back into a list of place dictionaries.
      - If the file doesn't exist yet, return [] rather than letting
        FileNotFoundError crash the program - this is exactly the
        kind of "likely error or unusual input" the brief asks you to
        handle.
      - csv.DictReader is worth looking at here.

Testing this module
--------------------
Write test_ functions the same way geoapify_client.py does, but:
  - use a separate test filename (e.g. "test_favourites.csv") so your
    tests never overwrite the real favourites.csv
  - clean up (delete) that test file at the end of each test, or in a
    small helper, so tests can be run repeatedly without leftover state
  - cover at least: saving then loading returns the same data (normal
    case), loading a file that doesn't exist (boundary/error case),
    and whatever duplicate-saving behaviour you chose above
  - add a run_tests() function at the bottom, same pattern as
    geoapify_client.py's, so a2_tests.py can call it
"""

import csv
import os


DEFAULT_FILE = "favourites.csv"
FIELDNAMES = ["name", "category", "address", "distance_m"]


def save_favourite(place, filename=DEFAULT_FILE):
  """Append a favourite to the CSV file unless it is already saved."""
  favourites = load_favourites(filename)
  if place in favourites:
    return False

  file_exists = os.path.exists(filename)
  with open(filename, "a", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
    if not file_exists or os.path.getsize(filename) == 0:
      writer.writeheader()
    writer.writerow({field: place.get(field, "") for field in FIELDNAMES})
  return True


def _parse_distance(value):
  """Restore CSV distances as numbers where possible."""
  try:
    number = float(value)
  except (TypeError, ValueError):
    return value
  return int(number) if number.is_integer() else number


def load_favourites(filename=DEFAULT_FILE):
  """Return saved favourites, or an empty list when no file exists."""
  if not os.path.exists(filename):
    return []

  with open(filename, "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    return [
      {
        "name": row.get("name", ""),
        "category": row.get("category", ""),
        "address": row.get("address", ""),
        "distance_m": _parse_distance(row.get("distance_m", "")),
      }
      for row in reader
    ]


def test_save_and_load_favourite():
  filename = "test_favourites.csv"
  place = {
    "name": "Test Cafe",
    "category": "food",
    "address": "Test Street",
    "distance_m": 125,
  }
  try:
    if os.path.exists(filename):
      os.remove(filename)
    assert save_favourite(place, filename) is True
    assert load_favourites(filename) == [place]
  finally:
    if os.path.exists(filename):
      os.remove(filename)


def test_load_missing_file_returns_empty_list():
  filename = "missing_test_favourites.csv"
  if os.path.exists(filename):
    os.remove(filename)
  assert load_favourites(filename) == []


def test_duplicate_favourite_is_not_saved_twice():
  filename = "test_favourites.csv"
  place = {
    "name": "Test Park",
    "category": "parks",
    "address": "Test Road",
    "distance_m": 300,
  }
  try:
    if os.path.exists(filename):
      os.remove(filename)
    assert save_favourite(place, filename) is True
    assert save_favourite(place, filename) is False
    assert load_favourites(filename) == [place]
  finally:
    if os.path.exists(filename):
      os.remove(filename)


def run_tests():
  """Run this module's tests and print a pass/fail summary."""
  tests = [obj for name, obj in globals().items()
       if name.startswith("test_") and callable(obj)]
  passed = 0
  for test in tests:
    try:
      test()
      print(f"PASS: {test.__name__}")
      passed += 1
    except AssertionError as error:
      print(f"FAIL: {test.__name__} -> {error}")
  print(f"{passed}/{len(tests)} tests passed.")
