# Definition of the main function
def main():
    # Prompts the user for input in camel case
    camel_case = input("Please enter variable name in camel case: ")
    # Calls a function to return the variable name in camel case as snake case
    snake_case = convert(camel_case)
    # Prints the variable name in snake case
    print(snake_case)
# Definition of a function to covnert a variable name from camel case to snake case
def convert(camel):
    # Checks (and replaces, if necessary) each character of the entered string in turn
    for n in camel:
        # Checks if the character is an alphabet in uppercase
        if n.upper() == n:
            # Converts "N" to "_n"
            camel = camel.replace(n, f"_{n.lower()}")
    # Returns the revised string upon the completion of the loop
    return camel
# Calling the main function
main()


