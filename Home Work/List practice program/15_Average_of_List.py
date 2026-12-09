# Find Average of Numbers

numbers = [10, 20, 30, 40, 50]

if not numbers:
    print("Cannot calculate the average of an empty list.")
else:
    total = 0

    for num in numbers:
        total += num

    average = total / len(numbers)

    print("List =", numbers)
    print("Total =", total)
    print("Count =", len(numbers))
    print("Average =", average)
