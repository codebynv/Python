# Copy Set

set1 = {10, 20, 30}
set2 = set1.copy()

print("Original Set =", set1)
print("Copied Set =", set2)
print("Are Both Same Object?", set1 is set2)

set2.add(40)
print("After modifying copy =", set2)
print("Original remains unchanged =", set1)

# copy() creates a separate set object (a shallow copy).