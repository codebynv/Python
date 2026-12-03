# Remove duplicate integer values without using set().

raw_values = input("Enter Numbers (space-separated): ").strip()

if not raw_values:
    print("No numbers entered.")
    raise SystemExit(0)

try:
    numbers = list(map(int, raw_values.split()))
except ValueError:
    print("Please enter integers separated by spaces.")
    raise SystemExit(1)

unique = []
for number in numbers:
    if number not in unique:
        unique.append(number)

print("Original List:", numbers)
print("Unique List:", unique)
