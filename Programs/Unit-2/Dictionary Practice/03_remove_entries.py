"""Compare pop, popitem, and clear for dictionary removal."""


def main():
    profile = {"name": "Aarav", "city": "Ahmedabad", "active": True}
    removed_city = profile.pop("city", "Unknown")
    print("Removed city:", removed_city)
    print("After pop:", profile)

    last_entry = profile.popitem()
    print("Removed last entry:", last_entry)
    print("After popitem:", profile)

    profile.clear()
    print("After clear:", profile)


if __name__ == "__main__":
    main()
