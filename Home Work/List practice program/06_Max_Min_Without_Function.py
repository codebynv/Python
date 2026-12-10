def find_min_max(numbers):
    """Return (minimum, maximum) from a non-empty sequence of numbers."""
    if not numbers:
        raise ValueError("numbers must not be empty")

    minimum = numbers[0]
    maximum = numbers[0]
    for num in numbers[1:]:
        if num > maximum:
            maximum = num
        if num < minimum:
            minimum = num
    return minimum, maximum


def main():
    numbers = [45, 12, 78, 23, 9, 56]
    minimum, maximum = find_min_max(numbers)
    print("List =", numbers)
    print("Maximum =", maximum)
    print("Minimum =", minimum)


if __name__ == "__main__":
    main()
