# Pop Item

numbers = [10, 20, 30, 40]
print("Original List:", numbers)

if not numbers:
    print("Cannot remove an item from an empty list.")
else:
    raw_index = input("Enter index to remove (press Enter for last item): ").strip()
    try:
        removed = numbers.pop() if raw_index == "" else numbers.pop(int(raw_index))
        print("Removed Item:", removed)
        print("Updated List:", numbers)
        print("Remaining Items:", len(numbers))
    except (ValueError, IndexError):
        print("Enter a valid integer index within the list range.")

# pop() returns the removed item; pop() without an index removes the last item.