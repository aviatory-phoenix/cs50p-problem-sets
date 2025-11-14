# Importing the inflect module
import inflect
p = inflect.engine()
# Defining an empty list names to store the names input by the user
names = []
# Definition of a function to add names to a list until Ctrl D is entered
def add_names():
    while True:
        try:
            # Name input and appended to list
            new_name = input("Enter name: ")
            names.append(new_name)
        # if Ctrl D is entered
        except EOFError:
            break
# Definition of the main function to print the names
# in the list on a new line with the relevant text
def main():
    add_names()
    print()
    print(f"Adieu, adieu, to {p.join(names)}")
# Calling the main function
main()
