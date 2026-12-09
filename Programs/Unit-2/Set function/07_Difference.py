# Difference of Sets

set1 = {10, 20, 30, 40}
set2 = {20, 40}

first_difference = set1.difference(set2)
second_difference = set2.difference(set1)

print("Set1 =", set1)
print("Set2 =", set2)
print("Set1 - Set2 =", first_difference)
print("Set2 - Set1 =", second_difference)

# Difference is directional: A - B may not equal B - A.