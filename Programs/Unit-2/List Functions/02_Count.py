# Count Occurrences

numbers = [10, 20, 30, 20, 40, 20]
print("List:", numbers)

try:
    target = int(input("Enter number to count: "))
    occurrences = numbers.count(target)
    print(f"{target} appears {occurrences} time(s).")
except ValueError:
    print("Please enter a valid integer.")