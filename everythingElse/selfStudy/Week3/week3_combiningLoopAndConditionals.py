choice = ""

while choice != "q":
    print("a) Add")
    print("v) View")
    print("q) Quit")
    choice = input("Choice: ")

    if choice == "a":
        print("Add selected")
    elif choice == "v":
        print("View selected")
    elif choice == "q":
        print("Goodbye")
    else:
        print("Unknown option") 