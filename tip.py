# Definition of a function to return the price as floating value
def dollars_to_float(d):
    d = float(d.removeprefix('$'))
    d = round(d, 1)
    return d
# Definition of a function to return the discount as a floating value
def percent_to_float(p):
    p = float(p.removesuffix('%'))
    p = round((p/100), 2)
    return p
# Definition of the main function to calculate and print the tip amount
def main():
    dollars = dollars_to_float(input("How much was the meal? (Please enter in the format $##.##)" ))
    percent = percent_to_float(input("What percentage would you like to tip? Please enter in the format ##%) "))
    tip = dollars * percent
    print(f"Leave ${tip:.2f}")
# Calling the main function
main()
