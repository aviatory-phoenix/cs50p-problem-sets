# Definition of the main function to prompt the user for input,
# validate it using the is_valid() function, and print the result
def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")
# Definition of lists including all letters and numbers accepted by the program
letters = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M",
           "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"]
numbers = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]
# Definition of a function to validate the user's input
def is_valid(s):
    # Checks if all associated functions return True i.e. all requirements
    # are met by the user's input and returns an appropriate boolean value
    if not is_any_punctuation(s):
        if is_valid_len(s):
            if starts_with_two_letters(s):
                if is_valid_numbers(s):
                    return True
    return False
# Definition of a function to check that there are no periods,
# spaces or punctuation marks in the input plate
def is_any_punctuation(str):
    for n in str:
        if n not in letters and n not in numbers:
            return True
    return False
# Definition of a function to check that the input plate is
# between 2 and 6 characters inclusive
def is_valid_len(str):
    if len(str) < 2 or len(str) > 6:
        return False
    return True
# Definition of a function to check that the
# input plate starts with two letters
def starts_with_two_letters(str):
    for n in str[0:2]:
        if n not in letters:
            return False
    return True
# Definition of a function to check that all the numbers are together at the end
# and that the first number is not 0
def is_valid_numbers(str):
    int_count = 0
    index = 0
    for n in str:
        if n in numbers:
            if int_count == 0:
                if n == "0":
                    return False
            invalid_num = False
            for c in str[index:]:
                if c not in numbers:
                    invalid_num = True
            if invalid_num:
                return False
            else:
                int_count += 1
        index += 1
    return True
# Calling the main function
if __name__ == "__main__":
    main()

