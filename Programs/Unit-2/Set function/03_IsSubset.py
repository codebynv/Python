# Check Subset

set1 = {10, 20}
set2 = {10, 20, 30, 40}

print("Set1 =", set1)
print("Set2 =", set2)
print("Is Subset:", set1.issubset(set2))
print("Is Proper Subset:", set1 < set2)

# A proper subset is a subset that is not equal to the other set.