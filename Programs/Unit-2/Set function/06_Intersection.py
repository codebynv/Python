# Intersection of Sets

set1 = {10, 20, 30, 40}
set2 = {20, 40, 60}

result = set1.intersection(set2)
print("Set1 =", set1)
print("Set2 =", set2)
print("Common Elements =", result)

# The & operator also returns the common elements.
print("Using & operator =", set1 & set2)
print("No. of common elements =", len(result))