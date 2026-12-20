# Build a list of five integers, then count how many are even
values = []
for value_number in range(5):
    value = int(input("Value: "))
    values.append(value)

even_count = 0
for value in values:
    if value % 2 == 0:
        even_count = even_count + 1
print(even_count) 
