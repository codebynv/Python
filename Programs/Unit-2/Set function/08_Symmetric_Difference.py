# Symmetric Difference

set1 = {10, 20, 30}
set2 = {20, 30, 40}

result = set1.symmetric_difference(set2)
print("Set1 =", set1)
print("Set2 =", set2)
print("Symmetric Difference =", result)

# Symmetric difference keeps elements that are in either set, but not both.
print("Using ^ operator =", set1 ^ set2)
print("Common elements =", set1.intersection(set2))