# Find the second largest and second smallest distinct values.

numbers = [45, 12, 78, 23, 9, 78, 9]
unique_numbers = sorted(set(numbers))

if len(unique_numbers) < 2:
    print("At least two distinct numbers are required.")
else:
    second_smallest = unique_numbers[1]
    second_largest = unique_numbers[-2]
    print("Distinct Values:", unique_numbers)
    print("Second Smallest:", second_smallest)
    print("Second Largest:", second_largest)
