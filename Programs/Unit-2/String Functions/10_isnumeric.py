# Check Numeric String

text = input("Enter String: ")

print("isnumeric() =", text.isnumeric())

try:
    number = float(text)
    print("Can be converted to a decimal number =", True)
    print("Value =", number)
except ValueError:
    print("Can be converted to a decimal number =", False)

# isNumeric() checks numeric characters, not decimal notation like 12.5.