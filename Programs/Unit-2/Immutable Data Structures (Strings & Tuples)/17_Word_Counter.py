# Program 17
# Count Number of Words and Their Frequencies

from collections import Counter

sentence = input("Enter a Sentence: ").strip()
words = sentence.casefold().split()

print("Total Words:", len(words))
if words:
    print("Word Frequencies:")
    for word, count in Counter(words).most_common():
        print(f"{word}: {count}")
else:
    print("No words were entered.")
