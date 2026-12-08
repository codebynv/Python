# Find Index

fruits = ["Apple", "Banana", "Mango", "Orange", "Banana"]
print("List:", fruits)

search_item = input("Enter fruit to find: ").strip()

try:
    position = fruits.index(search_item)
    print(f"First occurrence of {search_item!r} is at index {position}.")
    print("Total occurrences:", fruits.count(search_item))
except ValueError:
    print(f"{search_item!r} is not present in the list.")

# index() returns the first matching position.