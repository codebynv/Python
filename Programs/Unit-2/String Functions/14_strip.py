# Remove Leading and Trailing Characters

text = input("Enter String: ")

print("Original :", repr(text))
print("strip()  :", repr(text.strip()))
print("lstrip() :", repr(text.lstrip()))
print("rstrip() :", repr(text.rstrip()))

# strip() removes characters only from the beginning and end, not the middle.