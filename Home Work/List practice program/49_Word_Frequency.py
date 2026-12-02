# Count words case-insensitively while ignoring surrounding punctuation.

import re

sentence = input("Enter Sentence: ")
words = re.findall(r"[\w']+", sentence.casefold())

frequency = {}
for word in words:
    frequency[word] = frequency.get(word, 0) + 1

print("Word Frequency:", frequency)
print("Unique Words:", list(frequency))
if not words:
    print("No words were found.")
