# Program 04
# Extract Timestamp from Log

from datetime import datetime

log = input("Enter log line: ").strip()
timestamp_text = log[:19]

try:
    datetime.strptime(timestamp_text, "%Y-%m-%d %H:%M:%S")
except ValueError:
    print("Invalid log timestamp. Expected YYYY-MM-DD HH:MM:SS.")
else:
    print("Timestamp:", timestamp_text)
