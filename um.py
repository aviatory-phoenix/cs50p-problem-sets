# Importing the necessary module
import re
# Definition of the main function to get the user's input and call count() on it
def main():
    print(count(input("Text: ")))
# Definition of a function to return all instances whereby um appears as a word unto itself in the passed string
def count(s):
    # Ensures the regex is case-insensitive
    match = re.findall(r"(\bum\b)", s, re.IGNORECASE)
    # Match contains a list of all such instances
    return len(match)
# Calling the main function
if __name__ == "__main__":
    main()
