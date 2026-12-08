# Check Superset

set1 = {10, 20, 30, 40}
set2 = {10, 20}

print("Set1 =", set1)
print("Set2 =", set2)
print("Is Superset:", set1.issuperset(set2))
print("Is Proper Superset:", set1 > set2)

# A proper superset contains every item and has at least one extra item.