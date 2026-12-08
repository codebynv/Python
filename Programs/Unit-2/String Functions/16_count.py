# Count Occurrences of Substring

text = input("Enter String: ")
word = input("Enter Substring: ")

if word == "":
    print("Enter a non-empty substring to search.")
else:
    print("Count =", text.count(word))
    print("Overlapping matches are not counted separately.")

# count() returns the number of non-overlapping occurrences.