# Imports the necessary modules and function
from tabulate import tabulate
import sys
# Definition of a function to convert a csv file to a
# list of lists, taking file_name as argument
def csv_to_table(file_name):
    table = []
    # Opens the file for reading into file_contents
    with open(f"{file_name}") as file_contents:
        for line in file_contents:
            # Removes any leading whitespace
            line = line.rstrip()
            # Appends each line as a list of values to table[]
            table.append(line.split(","))
    # Returns the constructed table
    return table
# Definition of the main function
def main():
    try:
        # file_name initially set to all command-line arguments
        file_name = sys.argv[1:]
        # Program exits if there is more than one command-line argument
        if len(file_name) > 1:
            sys.exit("Too many command-line arguments")
        # file_name if there is exactly one command-line argument
        file_name = sys.argv[1]
        # Program exits if file_name has an invalid extension
        if not file_name.endswith(".csv"):
            sys.exit("Not a CSV file")
        # csv_to_table() returns the CSV file, if present, as a list of lists
        table = csv_to_table(file_name)
        # prints table, formatted as ASCII art, using tabulate() and an appropriate
        # table format, setting the first line of the CSV file as the headers
        print(tabulate(table, headers="firstrow", tablefmt="grid"))
    # Program exits if there are no command-line arguments
    except IndexError:
        sys.exit("Too few command-line arguments")
    # Program exits if the CSV file does not exist
    except FileNotFoundError:
        sys.exit("File does not exist")
# Calling the main function
main()
