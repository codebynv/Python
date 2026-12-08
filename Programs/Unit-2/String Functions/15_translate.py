# Translate Characters

text = input("Enter String: ")
old = input("Characters to Replace: ")
new = input("New Characters: ")

if len(old) != len(new):
    print("Both character groups must have the same length.")
else:
    table = str.maketrans(old, new)
    print("Translated:", text.translate(table))

# maketrans() maps each character in old to the character at the same position in new.