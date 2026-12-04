# Program 06
# Mask Credit Card Number

card = input("Enter Card Number: ").strip()
digits = card.replace(" ", "").replace("-", "")

if not digits.isdigit() or not 12 <= len(digits) <= 19:
    print("Invalid card number. Enter 12 to 19 digits.")
else:
    masked = "*" * (len(digits) - 4) + digits[-4:]
    print("Masked Card:", masked)
