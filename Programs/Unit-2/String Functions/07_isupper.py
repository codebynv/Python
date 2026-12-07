# Check Uppercase

text = input("Enter String: ")

if not any(char.isalpha() for char in text):
    print("The input has no letters, so uppercase status is undefined.")
else:
    print("All cased letters are uppercase =", text.isupper())

print("Digits and punctuation do not affect isupper().")