def _read_int(prompt):
    while True:
        raw = input(prompt).strip()
        try:
            return int(raw)
        except ValueError:
            print("Invalid number. Please enter a numeric value.")


def add_item(items):
    print("Your Selected Choice is Add In List")
    value = input("\n Enter a value ")
    items.append(value)
    print("Added.")


def display_items(items):
    print("Your Selected Choice is Display List")
    if not items:
        print("List Is Empty")
    else:
        print(items)


def update_item(items):
    print("Your Selected Choice is Update List")
    if not items:
        print("List Is Empty")
        return
    print(items)
    index = _read_int("Enter the Index you want to update: ")
    if 0 <= index < len(items):
        new_value = input("Enter the new value: ")
        items[index] = new_value
        print("Updated List:", items)
    else:
        print("Invalid Index!")


def search_item(items):
    print("Your Selected Choice is Searching In List")
    if not items:
        print("List is Empty")
        return
    print(items)
    search = input("Enter the value you want to search: ")
    if search in items:
        print("Value found in the list.")
    else:
        print("Value not found in the list.")


def delete_item(items):
    print("Your Selected Choice is Delete In List")
    if not items:
        print("List is Empty")
        return
    print(items)
    value = input("Enter the value you want to delete: ")
    if value in items:
        items.remove(value)
        print("Value deleted from the list.")
    else:
        print("Value not found in the list.")


def main():
    items = []
    actions = {
        1: add_item,
        2: display_items,
        3: update_item,
        4: search_item,
        5: delete_item,
    }

    while True:
        print("\n===========LIST CURD OPERATION============")
        print("1 For Add in List")
        print("2 For Display List")
        print("3 For Update List")
        print("4 For Searching In List")
        print("5 for delete in list")
        print("6 for exit")

        choice = _read_int("\nEnter Your Choice: ")

        if choice == 6:
            print("Exiting.")
            break

        action = actions.get(choice)
        if action is None:
            print("Enter a valid choice")
            continue
        action(items)


if __name__ == "__main__":
    main()
