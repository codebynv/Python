# Split String

text = input("Enter a sentence: ")

words = text.split()
print("Words:", words)
print("Word Count:", len(words))

# split() without an argument handles repeated spaces and tabs.