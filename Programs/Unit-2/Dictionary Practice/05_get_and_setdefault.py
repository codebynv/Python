"""Use get for safe reads and setdefault for default insertion."""


def main():
    inventory = {"pen": 12, "notebook": 5}

    print("Erasers:", inventory.get("eraser", 0))
    inventory.setdefault("eraser", 0)
    inventory.setdefault("pen", 1)  # Existing values are not overwritten.

    print("Inventory:", inventory)


if __name__ == "__main__":
    main()
