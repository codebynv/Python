# Program 18
# Extract Data from API Response

api_response = "name:John Doe|age:30|city:New York"

for item in api_response.split("|"):
    key, separator, value = item.partition(":")

    if not separator or not key.strip():
        print("Skipping malformed item:", item)
        continue

    print(key.strip(), "=", value.strip())
