# Union of Sets

set1 = {10, 20, 30}
set2 = {30, 40, 50}

result = set1.union(set2)
print("Set1 =", set1)
print("Set2 =", set2)
print("Union =", result)
print("Unique items in union =", len(result))

# The union contains every distinct element from both sets.
# The | operator is another way to calculate a union.
print("Using | operator =", set1 | set2)