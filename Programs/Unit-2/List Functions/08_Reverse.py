# Reverse List

numbers = [10, 20, 30, 40]
print("Original List:", numbers)

reversed_values = list(reversed(numbers))
print("Using reversed() (new list):", reversed_values)
print("Original after reversed():", numbers)

numbers.reverse()
print("Using reverse() (changes original):", numbers)

# reversed() returns an iterator; list() converts it into a list.