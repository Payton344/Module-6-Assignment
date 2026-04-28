#  Payton Sales
#  4 / 24 / 2026
#  SDEV220
#  Module 6 Programming Assignment - Section 13.3
#
#  13.3 Parse the date from today_string.

from datetime import datetime

# Read from the file
with open("today.txt", "r") as file:
    today_string = file.read()

# Convert string back to parsed date
parsed_date = datetime.strptime(today_string, "%Y-%m-%d")

# Output parsed date
print("The parsed date is: ", parsed_date)