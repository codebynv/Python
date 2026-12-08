# Frozen Set

numbers = frozenset([10, 20, 20, 30, 40])
print("Frozen Set =", numbers)
print("Contains 20:", 20 in numbers)
print("Unique item count:", len(numbers))

# Frozen sets are immutable and can be used as dictionary keys.
# numbers.add(50)  # AttributeError: frozenset has no add() method

lookup = {numbers: "fixed collection"}
print("Dictionary value:", lookup[numbers])