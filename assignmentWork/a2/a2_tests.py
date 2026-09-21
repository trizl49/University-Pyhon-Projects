"""
a2_tests.py
------------
Central test runner for Assignment 2. Run this file directly, or pick
"Run the automated tests" from the main.py menu, to run every test in
the project and see a pass/fail summary:

    python a2_tests.py

How it works: collect_tests() looks through a module for every
function whose name starts with test_ and calls each one, catching
AssertionError so one failing test doesn't stop the rest from running.

geoapify_client's tests are already wired in below - that module was
built under the assignment's one-permitted-GenAI-module rule (see
GENAI_DISCLOSURE.md), including its own tests. Once you've written
test_ functions in places_data.py and/or main.py yourself, add those
modules to the `modules` list below the same way.
"""

import geoapify_client
import places_data
# TODO: if you put test_ functions directly in main.py, uncomment:
# import main


def collect_tests(module):
    """Return every function in `module` whose name starts with test_."""
    return [
        obj for name, obj in vars(module).items()
        if name.startswith("test_") and callable(obj)
    ]


def run_all_tests():
    modules = [geoapify_client, places_data]

    total = 0
    passed = 0
    for module in modules:
        print(f"\n--- {module.__name__} ---")
        for test in collect_tests(module):
            total += 1
            try:
                test()
                print(f"PASS: {test.__name__}")
                passed += 1
            except AssertionError as e:
                print(f"FAIL: {test.__name__} -> {e}")
            except Exception as e:
                print(f"ERROR: {test.__name__} -> {e!r}")

    print(f"\n{passed}/{total} tests passed.")


if __name__ == "__main__":
    run_all_tests()
