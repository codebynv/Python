# Remove Item

fruits = ["Apple", "Banana", "Mango", "Orange"]
print("Original List:", fruits)

item = input("Enter fruit to remove: ").strip()
try:
    fruits.remove(item)
    print("Updated List:", fruits)
except ValueError:
    print(f"{item!r} is not present; the list remains unchanged.")