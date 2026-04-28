#  Payton Sales
#  4 / 24 / 2026
#  SDEV220
#  Module 6 Programming Assignment - Section 13.1
#
#  13.1 Write the current date as a string to the text file today.txt.

from datetime import date

# Get the date for today
today = date.today()

# Set date as string type
today_string = str(today)

# Open file called "today.txt"
file = open("today.txt", "w")

# Write to file "today.txt"
file.write(today_string)
file.close()

print("Date sent to today.txt as: ", today_string)