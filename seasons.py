# Importing the necessary modules and class
from datetime import date
import inflect
import sys
# Definition of the main function
def main():
    try:
        birthday = get_birthday()
        print(find_minuteage(birthday))
    except:
        # Program exits if the entered date does not conform to the YYYY-MM-DD format
        sys.exit("Invalid date")
# Definition of a function to get the user's input
def get_birthday():
    return input("Date of Birth: ")
# Definition of a function to calculate and print the age in minutes
def find_minuteage(birthday):
    # Converts the user's input into date
    birthday = date.fromisoformat(birthday)
    # date_today set to the current date
    date_today = date.today()
    # day_diff stores the difference between the entered and current date as a datetime object
    day_diff = date_today - birthday
    # Calcuting the difference in minutes
    minute_diff = day_diff.days * 1440
    # Converting the number into words and returning an appropriate output
    return f"{inflect.engine().number_to_words(minute_diff).replace(" and ", " ").capitalize()} minutes"
# Calling the main function
if __name__ == "__main__":
    main()
