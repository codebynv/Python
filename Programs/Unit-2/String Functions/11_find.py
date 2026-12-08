# Find Substring

text = input("Enter String: ")
word = input("Enter Substring: ")

position = text.find(word)

if position == -1:
    print("Substring Not Found")
else:
    print("First Position =", position)
    print("Search from index 0; positions are zero-based.")

# find() returns -1 when the substring is missing; it does not raise an error.