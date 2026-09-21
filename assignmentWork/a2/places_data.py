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
