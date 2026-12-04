# Program 15
# Extract Timestamp, Error Level and Message

log = "2023-01-04 12:30:45 ERROR-404 Connection_failed"

parts = log.split(maxsplit=2)

if len(parts) != 3:
    print("Invalid log format.")
else:
    timestamp = f"{parts[0]} {parts[1]}"
    error = parts[2].split(maxsplit=1)

    if len(error) != 2:
        print("Invalid log format: missing message.")
    else:
        print("Timestamp:", timestamp)
        print("Error Level:", error[0])
        print("Message:", error[1])
