# Importing the necessary modules
import csv
import sys
try:
    # Setting user_input to all command-line arguments
    user_input = sys.argv[1:]
    # Program exits if there are less than or more than 2 command-line arguments
    if len(user_input) < 2:
        sys.exit("Too few command-line arguments")
    if len(user_input) > 2:
        sys.exit("Too many command-line arguments")
    # Opens the file whose name is passed as the first command-line argument into before_file for reading
    # and the one whose named is passed as the second command-line argument into after_file for writing
    with open(user_input[0]) as before_file, open(user_input[1], "w") as after_file:
        reader = csv.DictReader(before_file)
        # Specifies the fieldnames of the CSV file being written to and writes them as headers
        writer = csv.DictWriter(after_file, fieldnames=["first", "last", "house"])
        writer.writeheader()
        for row in reader:
            # Splits the value for "name" in each line of the original CSV file and
            # stores them as first name and last name, stripping any whitespace
            last_name, first_name = row["name"].split(",")
            first_name = first_name.lstrip()
            # Writes each set of values in the appropriate fields
            writer.writerow({"first": first_name, "last": last_name, "house": row["house"]})
# Program exits if the first command-line argument cannot be read
except FileNotFoundError:
    sys.exit(f"Could not read {user_input[0]}")

