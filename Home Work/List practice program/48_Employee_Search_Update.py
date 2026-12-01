# Search and update employee names without duplicate case variants.

employees = ["Ram", "Shyam", "Mohan"]

name = input("Enter Employee Name: ").strip()

if not name:
    print("Employee name cannot be empty.")
else:
    index = next(
        (i for i, employee in enumerate(employees) if employee.casefold() == name.casefold()),
        None,
    )

    if index is not None:
        updated_name = input("Enter New Name: ").strip()
        if not updated_name:
            print("New employee name cannot be empty.")
        elif any(
            employee.casefold() == updated_name.casefold()
            for i, employee in enumerate(employees)
            if i != index
        ):
            print("That employee name already exists.")
        else:
            employees[index] = updated_name
            print("Employee updated.")
    else:
        employees.append(name)
        print("Employee added.")

print("Employees:", employees)
