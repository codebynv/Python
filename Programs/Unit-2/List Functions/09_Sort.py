# Sort List

numbers = [50, 20, 10, 40, 30]
print("Original List:", numbers)

ascending_copy = sorted(numbers)
print("sorted() ascending copy:", ascending_copy)
print("Original after sorted():", numbers)

numbers.sort(reverse=True)
print("After sort(reverse=True):", numbers)

# sorted() returns a new list; sort() changes the original list.