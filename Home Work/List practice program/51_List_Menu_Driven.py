# Menu-driven demonstration of common Python list operations.

items = []

while True:
    print("\n===== MENU =====")
    print("1.Append  2.Insert  3.Extend  4.Remove  5.Pop")
    print("6.Sort  7.Reverse  8.Count  9.Index  10.Copy")
    print("11.Clear  12.Display  13.Exit")
    choice = input("Enter Choice: ").strip()

    if choice == "1":
        items.append(input("Item: "))
    elif choice == "2":
        try:
            position = int(input("Position (0-based): "))
        except ValueError:
            print("Position must be an integer.")
            continue
        if not 0 <= position <= len(items):
            print(f"Position must be between 0 and {len(items)}.")
            continue
        items.insert(position, input("Item: "))
    elif choice == "3":
        items.extend(input("Enter items separated by spaces: ").split())
    elif choice == "4":
        item = input("Remove Item: ")
        if item in items:
            items.remove(item)
        else:
            print("Item not found.")
    elif choice == "5":
        if items:
            print("Removed:", items.pop())
        else:
            print("List is empty.")
    elif choice == "6":
        items.sort()
    elif choice == "7":
        items.reverse()
    elif choice == "8":
        print("Count:", items.count(input("Item: ")))
    elif choice == "9":
        item = input("Item: ")
        print("Index:", items.index(item) if item in items else "Item not found.")
    elif choice == "10":
        print("Copy:", items.copy())
    elif choice == "11":
        items.clear()
        print("List cleared.")
    elif choice == "12":
        print("Items:", items)
    elif choice == "13":
        break
    else:
        print("Choose a valid option from 1 to 13.")
