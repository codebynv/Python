# Shopping List Menu with input validation and case-insensitive matching.

items = []


def find_item(name):
    return next((index for index, value in enumerate(items) if value.casefold() == name.casefold()), None)


while True:
    print("\n1.Add  2.Remove  3.Search  4.Update  5.Sort  6.Display  7.Exit")
    choice = input("Enter Choice: ").strip()

    if choice == "1":
        item = input("Item: ").strip()
        if not item:
            print("Item name cannot be empty.")
        elif find_item(item) is not None:
            print("Item is already in the shopping list.")
        else:
            items.append(item)
            print("Item added.")

    elif choice in {"2", "3", "4"}:
        item = input("Item: ").strip()
        index = find_item(item)
        if index is None:
            print("Item not found.")
            continue

        if choice == "2":
            items.pop(index)
            print("Item removed.")
        elif choice == "3":
            print("Found:", items[index])
        else:
            replacement = input("New Item: ").strip()
            if not replacement:
                print("New item name cannot be empty.")
            elif find_item(replacement) not in (None, index):
                print("That item already exists.")
            else:
                items[index] = replacement
                print("Item updated.")

    elif choice == "5":
        items.sort(key=str.casefold)
        print("Shopping list sorted.")
    elif choice == "6":
        print("Shopping List:", items if items else "Empty")
    elif choice == "7":
        break
    else:
        print("Choose a valid option from 1 to 7.")
