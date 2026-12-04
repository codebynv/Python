# Program 21
# Password Validator

password = input("Enter Password: ")

requirements = {
    "at least 8 characters": len(password) >= 8,
    "at least one digit": any(ch.isdigit() for ch in password),
    "at least one special character (@#$%^&*!)": any(
        ch in "@#$%^&*!" for ch in password
    ),
}

failed = [rule for rule, passed in requirements.items() if not passed]

if failed:
    print("Invalid Password. Missing:")
    for rule in failed:
        print("-", rule)
else:
    print("Valid Password")
