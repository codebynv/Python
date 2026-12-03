# Split a list into chunks of a user-selected positive size.

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

try:
    size = int(input("Enter Chunk Size: "))
    if size <= 0:
        raise ValueError("Chunk size must be greater than zero.")
except ValueError as error:
    print("Invalid chunk size:", error)
    raise SystemExit(1)

chunks = [numbers[start:start + size] for start in range(0, len(numbers), size)]

if not chunks:
    print("The source list is empty; no chunks were created.")
else:
    for index, chunk in enumerate(chunks, start=1):
        print(f"Chunk {index}:", chunk)

print("Total Chunks:", len(chunks))
