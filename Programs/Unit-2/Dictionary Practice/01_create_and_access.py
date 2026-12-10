"""Create dictionaries and access values safely."""


def main():
    student = {"name": "Aarav", "semester": 3, "course": "B.Sc. IT"}
    print("Student:", student)
    print("Name:", student["name"])
    print("Missing key:", student.get("email", "Not provided"))


if __name__ == "__main__":
    main()
