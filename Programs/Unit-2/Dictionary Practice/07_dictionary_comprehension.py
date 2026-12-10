"""Build dictionaries concisely with comprehensions."""


def main():
    numbers = [1, 2, 3, 4, 5]
    squares = {number: number ** 2 for number in numbers}
    even_labels = {number: "even" for number in numbers if number % 2 == 0}

    print("Squares:", squares)
    print("Even labels:", even_labels)


if __name__ == "__main__":
    main()
