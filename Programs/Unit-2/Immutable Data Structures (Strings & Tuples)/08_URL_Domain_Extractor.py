# Program 08
# Extract Domain from URL

from urllib.parse import urlsplit

url = input("Enter URL: ").strip()

# urlsplit needs a scheme to recognize a hostname reliably.
if url and "://" not in url:
    url = "https://" + url

parsed_url = urlsplit(url)
domain = parsed_url.hostname

if domain:
    print("Domain:", domain.lower())
else:
    print("Invalid URL or missing domain.")
