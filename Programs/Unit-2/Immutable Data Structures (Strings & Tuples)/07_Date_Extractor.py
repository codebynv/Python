# Program 07
# Extract Year, Month and Day

from datetime import datetime

date_text = input("Enter Date (YYYY-MM-DD): ").strip()

try:
    parsed_date = datetime.strptime(date_text, "%Y-%m-%d")
except ValueError:
    print("Invalid date. Use a real date in YYYY-MM-DD format.")
else:
    print("Year:", parsed_date.strftime("%Y"))
    print("Month:", parsed_date.strftime("%m"))
    print("Day:", parsed_date.strftime("%d"))
