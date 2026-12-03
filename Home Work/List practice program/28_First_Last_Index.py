# Find the first and last occurrence without storing every matching index.

numbers = [10, 20, 30, 20, 40, 20]

try:
    value = int(input("Enter Number: "))
except ValueError:
    print("Please enter a valid integer.")
    raise SystemExit(1)

try:
    first_index = numbers.index(value)
    last_index = len(numbers) - 1 - numbers[::-1].index(value)
except ValueError:
    print("Value not found.")
else:
    print("First Index:", first_index)
    print("Last Index:", last_index)
