# Program 23
# Tuple Operations

numbers = (5, 10, 15, 20, 25, 30)

if numbers:
    print("Maximum:", max(numbers))
    print("Minimum:", min(numbers))
    print("Sum:", sum(numbers))
else:
    print("The tuple is empty.")

even = tuple(num for num in numbers if num % 2 == 0)
print("Even Numbers:", even)
