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
