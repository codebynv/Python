# Program 16
# Extract Base URL and Query Parameters

from urllib.parse import urlsplit, parse_qsl

url = input("Enter URL: ").strip()
parsed_url = urlsplit(url)

base_url = parsed_url._replace(query="", fragment="").geturl()
query_parameters = parse_qsl(parsed_url.query, keep_blank_values=True)

print("Base URL:", base_url)

if query_parameters:
    print("Query Parameters:")
    for key, value in query_parameters:
        print(f"{key} = {value}")
else:
    print("No query parameters found.")
