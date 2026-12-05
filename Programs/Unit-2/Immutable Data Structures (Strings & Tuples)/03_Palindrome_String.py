# Program 03
# Check whether a string is a palindrome

text = input("Enter a string: ")
normalized = "".join(character.casefold() for character in text if character.isalnum())

if normalized and normalized == normalized[::-1]:
    print("Palindrome")
else:
    print("Not Palindrome")
