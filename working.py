# Importing the necessary module
import re
# Definition of the main function to get the user's input and call convert() on it
def main():
    print(convert(input("Hours: ")))
# Definition of the function convert() to convert 12 hour notation into 24 hour notation
def convert(s):
    # Checks that the input is of an acceptable format
    if match:= re.search(r"(\d?\d)(:\d\d)? (AM|PM) to (\d?\d)(:\d\d)? (AM|PM)", s):
        # First capture group returns the hour of the start time
        start_hour = int(match.group(1))
        # Checks that the value for start_hour is appropriate
        if start_hour == 0 or start_hour > 12:
            raise ValueError
        # Second capture group returns the minutes of the start time
        if match.group(2):
            start_min = match.group(2).strip(":")
            start_min = int(start_min)
            # Checks that the value for start_min is appropriate
            if start_min > 59:
                raise ValueError
        else:
            # start_min automatically set to 0 if the user has only entered the hour e.g. "9 AM"
            start_min = 0
        # Third capture group returns the meridiem of the start time i.e. AM or PM
        start_ampm = match.group(3)
        # Fourth capture group returns the hour of the end time
        end_hour = int(match.group(4))
        # Checks that the value for end_hour is appropriate
        if end_hour == 0 or start_hour > 12:
            raise ValueError
        # Fifth capture group returns the minutes of the end time
        if match.group(5):
            end_min = match.group(5).strip(":")
            end_min = int(end_min)
            # Checks that the value for end_min is appropriate
            if end_min > 59:
                raise ValueError
        else:
            # end_min automatically set to 0 if the user has only entered the hour e.g. "9 PM"
            end_min = 0
        # Sixth capture group returns the meridiem of the end time i.e. AM or PM
        end_ampm = match.group(6)
        # Converting a time in PM to 24 hour notation
        if start_ampm == "PM":
            if start_hour < 12:
                start_hour = start_hour + 12
        # Converting a time in AM to 24 hour notation
        else:
            if start_hour == 12:
                start_hour = start_hour - 12
        # Repeating the process for the end time
        if end_ampm == "PM":
            if end_hour != 12:
                end_hour = end_hour + 12
        else:
            if end_hour == 12:
                end_hour = end_hour - 12
        # Returning the times in 24 hour notation, retaining the rest of the original statement, all fields formatted to leading zeros
        return(f"{start_hour:02}:{start_min:02} to {end_hour:02}:{end_min:02}")
    # Raises a ValueError if the format does not match the one specified in the regex
    else:
        raise(ValueError)
# Calling the main function
if __name__ == "__main__":
    main()
