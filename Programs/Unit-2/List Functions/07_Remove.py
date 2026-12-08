# Remove Item

fruits = ["Apple", "Banana", "Mango", "Orange", "Banana"]
print("Original List:", fruits)

item = input("Enter fruit to remove: ").strip()
try:
    fruits.remove(item)
    print("Updated List:", fruits)
    print("Remaining occurrences:", fruits.count(item))
except ValueError:
    print(f"{item!r} is not present; the list remains unchanged.")

# remove() deletes only the first matching occurrence.