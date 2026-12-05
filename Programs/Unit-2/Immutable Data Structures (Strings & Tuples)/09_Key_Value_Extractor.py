# Program 09
# Extract Key and Value

text = input("Enter key=value pair: ")
key, separator, value = text.partition("=")

if not separator or not key.strip():
    print("Invalid input. Expected a non-empty key=value pair.")
else:
    print("Key:", key.strip())
    print("Value:", value.strip())
