# Reverse List

numbers = [10, 20, 30, 40]
print("Original List:", numbers)

reversed_values = list(reversed(numbers))
print("Using reversed() (new list):", reversed_values)

numbers.reverse()
print("Using reverse() (changes original):", numbers)