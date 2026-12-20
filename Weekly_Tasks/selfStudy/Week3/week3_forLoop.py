 # Print the numbers from 1 to 20
for n in range(1, 21):
    print(n)

# Print multiples of 5 from 5 to 50
for n in range(5, 51, 5):
    print(n)

# Print each character of a user-entered name on its own line
name = input("Name: ")
for ch in name:
    print(ch)

# Ask for four prices and print the total
total = 0
for price_number in range(4):
    price = float(input("Price: "))
    total = total + price
print(total) 