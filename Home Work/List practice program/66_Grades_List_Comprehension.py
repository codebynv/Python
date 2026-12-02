# Convert marks into letter grades after validating the score range.

marks = [95, 82, 74, 68, 55, 40]


def grade_for(mark):
    if not isinstance(mark, (int, float)) or not 0 <= mark <= 100:
        raise ValueError(f"Invalid mark: {mark}. Marks must be between 0 and 100.")
    return (
        "A" if mark >= 90 else
        "B" if mark >= 80 else
        "C" if mark >= 70 else
        "D" if mark >= 60 else
        "F"
    )


grades = [grade_for(mark) for mark in marks]

print("Marks:", marks)
print("Grades:", grades)
