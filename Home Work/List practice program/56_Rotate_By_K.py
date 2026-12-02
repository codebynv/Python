# Rotate a list left and right by any integer offset.

numbers = [10, 20, 30, 40, 50]

try:
    rotation = int(input("Enter Rotation: "))
except ValueError:
    print("Rotation must be an integer.")
    raise SystemExit(1)

if not numbers:
    left = right = []
else:
    steps = rotation % len(numbers)
    left = numbers[steps:] + numbers[:steps]
    right = numbers[-steps:] + numbers[:-steps] if steps else numbers.copy()

print("Original:", numbers)
print("Left:", left)
print("Right:", right)
