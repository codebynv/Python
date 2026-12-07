# Extend List

list1 = [10, 20, 30]
list2 = [40, 50, 60]

print("List 1:", list1)
print("List 2:", list2)

extended = list1.copy()
extended.extend(list2)
print("After extend():", extended)

appended = list1.copy()
appended.append(list2)
print("After append():", appended)

# extend() adds each item; append() adds the entire list as one item.