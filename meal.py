# Definition of the main function to input, convert and range-check time
# and output an appropriate response
def main():
    inputtime = input("What's the time? ")
    if 7.0 <= convert(inputtime) <= 8.0:
        print("breakfast time")
    elif 12.0 <= convert(inputtime) <= 13.0:
        print("lunch time")
    elif 18.0 <= convert(inputtime) <= 19.0:
        print("dinner time")
# Definition of a function to convert the input time into a floating value
def convert(time):
    # Separates the hours from the minutes and stores them in different variables
    hours, minutes = time.split(":")
    # Returns the number of hours as an integer
    hours = int(hours)
    # If the time entered is p.m.
    if minutes.endswith("p.m."):
        minnumber, ampm = minutes.split()
        minnumber = int(minnumber)
        # Special arrangement for 12:00 - 12:59 p.m.
        if hours == 12:
            time = float(hours + (minnumber/60))
        else:
            time = float(hours + 12 + (minnumber/60))
    # If the time entered is a.m.
    elif minutes.endswith("a.m."):
        minnumber, ampm = minutes.split()
        minnumber = int(minnumber)
        # Special arrangement for 12:00 - 12:59 a.m.
        if hours == 12:
            time = float((hours-12) + (minnumber/60))
        else:
            time = float(hours + (minnumber/60))
    # If time is entered without a.m. or p.m.
    else:
        minutes = int(minutes)
        time = float(hours + (minutes/60))
    return time
# calling the main function
if __name__ == "__main__":
    main()
