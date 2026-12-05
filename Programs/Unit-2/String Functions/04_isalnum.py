# Check Alphanumeric

text = input("Enter String: ")

if text == "":
    print("Input is empty; isalnum() returns False.")
else:
    print("Contains only letters and numbers =", text.isalnum())