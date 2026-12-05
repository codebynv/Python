# Find Length of String

text = input("Enter String: ")

print("Length =", len(text))
print("Is empty =", len(text) == 0)
print("Length without surrounding whitespace =", len(text.strip()))