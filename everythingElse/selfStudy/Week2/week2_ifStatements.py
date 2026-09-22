attendance = int(input("Attendance %: "))

if attendance < 0 or attendance > 100:
    print("Invalid attendance value")
elif attendance >= 90:
    print("Excellent attendance")
elif attendance >= 75:
    print("Satisfactory attendance")
else:
    print("At risk attendance")