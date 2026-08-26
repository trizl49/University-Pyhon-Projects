age = int(input("Enter an age: "))
student = input("Are you a student (yes or no): ")

if age <= 18 or student == "yes":
    print("Discount eligible")
else:
    print("standard entry")