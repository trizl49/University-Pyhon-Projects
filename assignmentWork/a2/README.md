# Nearby Places Finder - KIT101 Assignment 2

Find food, museums, parks, nightlife, or sightseeing spots near a city
from the terminal, using the Geoapify Geocoding and Places APIs.

## Setup

1. Install Python 3.9+.
2. Install the one third-party package this project uses:
   ```
   pip install requests
   ```
3. Get a free Geoapify API key (see the walkthrough your tutor/marker
   has, or apidocs.geoapify.com/docs/places/#quick-start) and set it
   as an environment variable - **do not paste the key directly into
   any .py file**, since this project will be submitted:

   macOS/Linux (bash/zsh):
   ```
   export GEOAPIFY_API_KEY="your-key-here"
   ```
   Windows (PowerShell):
   ```
   $env:GEOAPIFY_API_KEY="your-key-here"
   ```
   To make it permanent rather than per-terminal-session, add the
   `export` line to your `~/.bashrc`/`~/.zshrc`, or set it under
   Windows' "Environment Variables" system settings.

## Running the program

```
python main.py
```

[STUDENT TO COMPLETE: once main_menu() is finished, update this
section to describe the actual menu options and any command-line
arguments, if you add any.]

## Running the tests

```
python a2_tests.py
```

This runs every `test_` function across the project's modules and
prints a pass/fail summary. Tests never make a real network call -
they use mocked (fake) API responses so they run the same way every
time, regardless of network access or API quota.

## Project files

| File | Purpose |
|---|---|
| `main.py` | Menu, user input, and program flow |
| `geoapify_client.py` | Talks to the Geoapify Geocoding and Places APIs (built with GenAI assistance - see `GENAI_DISCLOSURE.md`) |
| `places_data.py` | Saves and loads favourite places from `favourites.csv` |
| `a2_tests.py` | Central test runner |
| `favourites.csv` | Created automatically the first time you save a favourite |

## Data source and acknowledgements

Place and address data is provided by [Geoapify](https://www.geoapify.com/),
which sources places from [OpenStreetMap](https://www.openstreetmap.org/copyright)
contributors. [STUDENT TO COMPLETE: add any other libraries, tutorials,
or sources you use as the project grows, for your report's references
section.]
