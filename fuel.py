import sys
# Main function inputs a string for a fraction and calls the relevant
# functions to convert it into a numerical percentage and output
# an appropriate message
def main():
    fraction = input("Fraction: ")
    percentage = convert(fraction)
    output = gauge(percentage)
    # Prints the string returned by gauge()
    print(output)
# Converts the fraction-containing string into a numerical percentage
# of type int
def convert(fraction):
    # Stores the numerator and denominator as separate strings
    X, Y = (fraction.split("/"))
    # Converts them both to int including support for negative fractions
    X = int(X)
    Y = int(Y)
    # Raises a ValueError if fraction is negative or greater than 1
    if Y == 0:
        raise ZeroDivisionError()
    elif X > Y or X < 0 or Y < 0:
        raise ValueError()
    # Converts the fraction to a percentage, rounded to the nearest int
    percentage = round(X/Y * 100)
    return percentage
# Returns an appropriate output message based on the value of percentage
def gauge(percentage):
    # Returns special outputs for percentage values below 1 and above 99
    if percentage <= 1:
        return "E"
    elif percentage >= 99:
        return "F"
    # Returns the percentage (to the nearest int) for values between 1% and 99% inclusive
    else:
        return f"{percentage}%"
# Calling the main function
if __name__ == "__main__":
    main()

    