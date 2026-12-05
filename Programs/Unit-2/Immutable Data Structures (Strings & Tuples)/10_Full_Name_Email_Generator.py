# Program 10
# Generate Full Name and Email

first_name = input("Enter First Name: ").strip()
last_name = input("Enter Last Name: ").strip()

if not first_name or not last_name:
    print("Both first and last names are required.")
else:
    full_name = f"{first_name} {last_name}"
    email = f"{first_name.casefold()}.{last_name.casefold()}@example.com"
    print("\nHello,", full_name)
    print("Full Name:", full_name)
    print("Email:", email)
