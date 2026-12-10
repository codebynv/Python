"""Merge dictionaries using update and the union operator."""


def main():
    defaults = {"theme": "light", "language": "en"}
    preferences = {"theme": "dark", "notifications": True}

    merged_with_union = defaults | preferences
    merged_with_update = defaults.copy()
    merged_with_update.update(preferences)

    print("Union result:", merged_with_union)
    print("Update result:", merged_with_update)
    print("Original defaults:", defaults)


if __name__ == "__main__":
    main()
