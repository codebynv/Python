# Interleave two lists while preserving every value, including None.

from itertools import zip_longest

list1 = [1, None, 5]
list2 = [2, 4, 6, 8]
_MISSING = object()

result = [
    item
    for pair in zip_longest(list1, list2, fillvalue=_MISSING)
    for item in pair
    if item is not _MISSING
]

print("First List:", list1)
print("Second List:", list2)
print("Interleaved List:", result)
