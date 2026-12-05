# Insert Item

numbers = [10, 20, 40, 50]
print("Before Insert:", numbers)

try:
    position = int(input(f"Enter insertion index (-{len(numbers)} to {len(numbers)}): "))
    value = int(input("Enter number to insert: "))
    numbers.insert(position, value)
    print("After Insert:", numbers)
except ValueError:
    print("Please enter valid integers.")