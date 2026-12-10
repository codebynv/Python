"""Iterate over dictionary keys, values, and key-value pairs."""


def main():
    marks = {"Python": 88, "DBMS": 84, "Linux": 91}

    for subject in marks:
        print("Subject:", subject)

    for score in marks.values():
        print("Score:", score)

    for subject, score in marks.items():
        print(f"{subject}: {score}")


if __name__ == "__main__":
    main()
