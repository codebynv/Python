# Program 19
# Extract Username and Domain

email = input("Enter Email: ").strip()

if email.count("@") != 1:
    print("Invalid email: enter exactly one @ symbol.")
else:
    username, domain = email.split("@")

    if not username or not domain or "." not in domain:
        print("Invalid email: username or domain is missing.")
    else:
        print("Username:", username)
        print("Domain:", domain)
