def calculate_bmi(weight_kg, height_m):
    """Return BMI rounded to 2 decimals."""
    weight = float(weight_kg)
    height = float(height_m)
    if weight <= 0:
        raise ValueError("Weight must be greater than zero.")
    if height <= 0:
        raise ValueError("Height must be greater than zero.")
    return round(weight / (height ** 2), 2)


def bmi_category(bmi):
    """Return BMI category label."""
    value = float(bmi)
    if value < 18.5:
        return "Underweight"
    if value < 25:
        return "Normal"
    if value < 30:
        return "Overweight"
    return "Obese"


def main():
    try:
        weight = float(input("Enter Weight (kg): "))
        height = float(input("Enter Height (m): "))
        bmi = calculate_bmi(weight, height)
    except ValueError as exc:
        print(f"Invalid input: {exc}")
        return

    print(f"\nBMI = {bmi}")
    print(f"Category : {bmi_category(bmi)}")


if __name__ == "__main__":
    main()
