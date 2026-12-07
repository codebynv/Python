# Append Item to List

numbers = [10, 20, 30]
print("Before Append:", numbers)

try:
    value = int(input("Enter an integer to append: "))
    numbers.append(value)
    print("After Append:", numbers)
except ValueError:
    print("Invalid input. Please enter an integer.")