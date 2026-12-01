# Menu-driven student record management with input validation.

students = []


def read_marks(prompt):
    try:
        marks = float(input(prompt))
    except ValueError:
        print("Marks must be a number.")
        return None

    if not 0 <= marks <= 100:
        print("Marks must be between 0 and 100.")
        return None
    return marks


def find_student(name):
    return next((student for student in students if student["name"].casefold() == name.casefold()), None)


while True:
    print("\\n1.Add  2.Display  3.Search  4.Update  5.Delete")
    print("6.Sort by Name  7.Sort by Marks  8.Topper  9.Average  10.Exit")
    choice = input("Choice: ").strip()

    if choice == "1":
        name = input("Name: ").strip()
        if not name:
            print("Name cannot be empty.")
            continue
        if find_student(name):
            print("A student with this name already exists.")
            continue
        marks = read_marks("Marks (0-100): ")
        if marks is not None:
            students.append({"name": name, "marks": marks})

    elif choice == "2":
        for student in students:
            print(f"{student['name']}: {student['marks']:.2f}")
        if not students:
            print("No student records available.")

    elif choice in {"3", "4", "5"}:
        name = input("Student Name: ").strip()
        student = find_student(name)
        if not student:
            print("Student not found.")
            continue

        if choice == "3":
            print(student)
        elif choice == "4":
            marks = read_marks("New Marks (0-100): ")
            if marks is not None:
                student["marks"] = marks
        else:
            students.remove(student)
            print("Student record deleted.")

    elif choice == "6":
        students.sort(key=lambda item: item["name"].casefold())
    elif choice == "7":
        students.sort(key=lambda item: item["marks"], reverse=True)
    elif choice == "8":
        if students:
            print("Topper:", max(students, key=lambda item: item["marks"]))
        else:
            print("No student records available.")
    elif choice == "9":
        if students:
            average = sum(student["marks"] for student in students) / len(students)
            print(f"Average Marks = {average:.2f}")
        else:
            print("No student records available.")
    elif choice == "10":
        print("Exiting student record manager.")
        break
    else:
        print("Choose a valid option from 1 to 10.")
