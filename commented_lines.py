# Importing the sys module
import sys
try:
    # file_name set as a list of all CLIs
    file_name = sys.argv[1:]
    # Program exits if there is more than one CLI
    if len(file_name) > 1:
        print("Too many command-line arguments")
        sys.exit(1)
    # If there is exactly one CLI
    file_name = sys.argv[1]
    # Program exits if file_name has an invalid extension
    if not file_name.endswith(".py"):
        print("Not a python file")
        sys.exit(1)
    # Opens file_name via the variable file_contents for reading
    with open(f"{file_name}") as file_contents:
        line_count = 0
        # Examines each line in turn
        for line in file_contents:
            # Removes any preceding whitespace
            line = line.lstrip()
            # If the line is not a blank line
                if line != "":
                # If the line is not a comment
                if not line.startswith("#"):
                    # Increments line_count by 1
                    line_count += 1
    # Prints the total number of lines in the file, excluding blank lines and comments
    print(line_count)
# Program exits if there is no CLI
except IndexError:
    print("Too few command-line arguments")
    sys.exit(1)
# Program exits if the file does not exist
except FileNotFoundError:
    print("File does not exist")
    sys.exit(1)
