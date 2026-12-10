"""Store and access structured records with nested dictionaries."""


def main():
    students = {
        "S101": {"name": "Aarav", "semester": 3, "marks": 86},
        "S102": {"name": "Diya", "semester": 3, "marks": 92},
    }

    for student_id, details in students.items():
        print(f"{student_id}: {details['name']} scored {details['marks']}")

    students["S101"]["marks"] = 89
    print("Updated record:", students["S101"])


if __name__ == "__main__":
    main()
