# Find missing integers between the smallest and largest input values.

numbers = [2, 4, 7, 8, 10]

if not numbers:
    print("No values supplied.")
else:
    present = set(numbers)
    missing = [
        value
        for value in range(min(present), max(present) + 1)
        if value not in present
    ]
    print("Missing Numbers:", missing)
