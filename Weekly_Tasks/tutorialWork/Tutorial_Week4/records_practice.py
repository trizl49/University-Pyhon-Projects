pets = [
    {"name": "Milo",    "species": "cat",      "age": 3},
    {"name": "Ruby",    "species": "dog",      "age": 7},
    {"name": "Sunny",   "species": "bird",     "age": 2},
    {"name": "Monty",   "species": "wombat",   "age": 4}
]

for pet in pets:
    print(pet["name"], "is a", pet["species"], "he is", pet["age"], "years old")