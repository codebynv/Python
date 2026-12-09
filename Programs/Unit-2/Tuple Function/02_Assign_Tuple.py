# Tuple Unpacking

student = ("Nirav", 19, "B.Sc IT")
name, age, course = student

print("Name :", name)
print("Age :", age)
print("Course :", course)

# The number of variables must match the number of tuple elements.

first, *middle, last = (10, 20, 30, 40, 50)
print("First :", first)
print("Middle :", middle)
print("Last :", last)