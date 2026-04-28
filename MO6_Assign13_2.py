#  Payton Sales
#  4 / 24 / 2026
#  SDEV220
#  Module 6 Programming Assignment - Section 13.2
#
#  13.2 Read the text file today.txt into the string today_string.

from datetime import date

# Open today.txt and read today_string
with open("today.txt", "r") as file:
    today_string = file.read()

# Return date as string
print("The Date is: ", today_string)