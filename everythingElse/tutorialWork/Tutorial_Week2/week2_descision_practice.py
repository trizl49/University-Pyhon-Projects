score = int(input("Enter a test score (must be a number): "))

if score >= 80:
    print("HD")
elif score >= 70:
    print("DN")
elif score >= 60:
    print("CR")
elif score >= 50:
    print ("PP")
else:
    print("NN")
