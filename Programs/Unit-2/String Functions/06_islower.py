# Check Lowercase

text = input("Enter String: ")

if not any(char.isalpha() for char in text):
    print("The input has no letters, so lowercase status is undefined.")
else:
    print("All cased letters are lowercase =", text.islower())

print("Digits and punctuation do not affect islower().")