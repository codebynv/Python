"""Add new dictionary entries and update existing values."""


def update_student(student, key, value):
    student[key] = value
    return student


def main():
    student = {"name": "Aarav", "semester": 2}
    update_student(student, "semester", 3)
    update_student(student, "course", "B.Sc. IT")
    print(student)


if __name__ == "__main__":
    main()
