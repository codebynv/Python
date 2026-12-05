# Count Elements in Tuple

numbers = (10, 20, 30, 20, 40, 20, 50)

print("Tuple:", numbers)

try:
    value = int(input("Enter a number to count: "))
except ValueError:
    print("Please enter a valid integer.")
else:
    print(f"{value} appears {numbers.count(value)} time(s)")
