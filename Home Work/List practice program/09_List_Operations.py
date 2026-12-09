# Append, Insert and Remove Elements

numbers = [10, 20, 30]

print("Original List =", numbers)

numbers.append(40)
print("After Append =", numbers)

numbers.insert(1, 15)
print("After Insert =", numbers)

try:
    value_to_remove = int(input("Enter a value to remove: "))
except ValueError:
    print("Please enter a valid integer.")
else:
    try:
        numbers.remove(value_to_remove)
    except ValueError:
        print(f"{value_to_remove} is not present in the list.")
    else:
        print("After Remove =", numbers)

print("Final List =", numbers)
