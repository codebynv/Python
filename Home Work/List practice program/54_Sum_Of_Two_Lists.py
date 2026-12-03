# Add corresponding values from two lists of equal length.

list1 = [10, 20, 30, 40]
list2 = [1, 2, 3, 4]

if len(list1) != len(list2):
    raise ValueError("Both lists must have the same number of elements.")

result = [left + right for left, right in zip(list1, list2)]

print("First List:", list1)
print("Second List:", list2)
print("Element-wise Sum:", result)
