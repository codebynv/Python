"""Count repeated values using a dictionary."""


def count_frequency(values):
    counts = {}
    for value in values:
        counts[value] = counts.get(value, 0) + 1
    return counts


def main():
    responses = ["yes", "no", "yes", "maybe", "no", "yes"]
    print("Frequencies:", count_frequency(responses))


if __name__ == "__main__":
    main()
