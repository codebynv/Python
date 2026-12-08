# Find Index of Substring

text = input("Enter String: ")
word = input("Enter Substring: ")

try:
    position = text.index(word)
    print("First Position =", position)
except ValueError:
    print("Substring Not Found")

# Unlike find(), index() raises ValueError when the substring is absent.