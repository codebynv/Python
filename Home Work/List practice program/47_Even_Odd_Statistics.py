# Split a user-provided sequence into even and odd values.

try:
    numbers = list(map(int, input("Enter 15 Numbers: ").split()))
except ValueError:
    print("Please enter whole numbers separated by spaces.")
    raise SystemExit(1)

if len(numbers) != 15:
    print(f"Expected exactly 15 numbers; received {len(numbers)}.")
    raise SystemExit(1)

even = [number for number in numbers if number % 2 == 0]
odd = [number for number in numbers if number % 2 != 0]

print("Even:", even)
print("Odd:", odd)
print("Even Count:", len(even))
print("Odd Count:", len(odd))

if even:
    print("Even Sum:", sum(even))
    print("Even Max:", max(even))
    print("Even Min:", min(even))
else:
    print("No even numbers were entered.")

if odd:
    print("Odd Sum:", sum(odd))
    print("Odd Max:", max(odd))
    print("Odd Min:", min(odd))
else:
    print("No odd numbers were entered.")
