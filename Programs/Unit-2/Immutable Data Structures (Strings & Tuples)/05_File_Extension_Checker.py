# Program 05
# Check File Type

from pathlib import Path

filename = input("Enter File Name: ").strip()
extension = Path(filename).suffix.lower()

file_types = {
    ".txt": "Text File",
    ".py": "Python File",
    ".doc": "Document File",
    ".docx": "Document File",
}

if not filename or extension == "":
    print("Please enter a filename with an extension.")
else:
    print(file_types.get(extension, "Unknown File Type"))
