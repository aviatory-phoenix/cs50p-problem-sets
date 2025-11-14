# List containing the names of the months of the year
months = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December",
]


# Definition of the main function to call input_split()
# and print the return values in an appropriate format
def main():
    month, date, year = input_split()
    # Adds leading zeros to each of the numerical values
    print(f"{int(year):04}-{int(month):02}-{int(date):02}")


# Definition of a function to input, validate and split the value for date
def input_split():
    while True:
        try:
            input_date = input("Enter date: ")
            # If the date entered is in the format: mm/dd/yyyy
            if "/" in input_date:
                m, d, y = input_date.split("/")
                # Ensures that month number is in the range 1 to 12 while date
                # number is in the range 1 to 31 inclusive, and year is 1 AD or later
                if 1 <= int(m) <= 12 and 1 <= int(d) <= 31 and int(y) >= 1:
                    # Returns the integer values for each of month, date and year
                    return m, d, y
            # If the date entered is in the format: (month name) dd, yyyy
            elif "," in input_date:
                m, d, y = input_date.split()
                # Removes "," from the variable containing date
                d = d.replace(",", "")
                # Ensures the program is case-insensitive and entered month value
                # matches the format in months[]
                m = m.capitalize()
                if m in months:
                    # Converts month to a number
                    m_num = months.index(m) + 1
                    # Checks if date and year are within the appropriate ranges
                    if 1 <= int(d) <= 31 and int(y) >= 1:
                        # Returns the integer values for month, date and year
                        return m_num, d, y
        # If the input does not conform to either of the accepted formats
        except:
            # Reprompts the user
            continue


# Calling the main function
main()
