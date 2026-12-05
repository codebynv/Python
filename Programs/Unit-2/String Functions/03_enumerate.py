# Enumerate Characters

text = input("Enter String: ")

if not text:
    print("The string is empty.")
else:
    for index, value in enumerate(text, start=1):
        print(f"Position {index}: {value}")