# Find Index

fruits = ["Apple", "Banana", "Mango", "Orange"]
print("List:", fruits)

search_item = input("Enter fruit to find: ").strip()

try:
    position = fruits.index(search_item)
    print(f"{search_item} found at index {position}.")
except ValueError:
    print(f"{search_item!r} is not present in the list.")