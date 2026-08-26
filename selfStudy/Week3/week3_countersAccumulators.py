 # Ask for five temperatures, then print their sum and average
total = 0
for reading_number in range(5):
    t = float(input("Temp: "))
    total = total + t
print(total)
print(total / 5)

# Count how many of six inputs are negative
negatives = 0
for input_number in range(6):
    n = int(input("n: "))
    if n < 0:
        negatives = negatives + 1
print(negatives)

# From numbers 1 to 20, count how many are divisible by 3
count = 0
for n in range(1, 21):
    if n % 3 == 0:
        count = count + 1
print(count)

# From numbers 1 to 50, add only numbers greater than 30
total = 0
for n in range(1, 51):
    if n > 30:
        total = total + n
print(total) 