# Tuple Slicing

numbers = (10, 20, 30, 40, 50, 60)

print("Original Tuple:", numbers)
print("First Three:", numbers[:3])
print("Middle Elements:", numbers[2:5])
print("Last Two:", numbers[-2:])
print("Reverse:", numbers[::-1])
print("Every Second Element:", numbers[::2])

empty_tuple = ()
print("Empty Tuple Slice:", empty_tuple[:3])
