def main():
    # Prompts the user for input
    greeting = input("Greeting: ")
    # Removes any leading whitespace
    greeting = greeting.lstrip()
    # Calls the function value() to determine the amount owed
    # (if any) based on the user's input
    amount_owed = value(greeting)
    # Prints the amount owed
    print(f"${amount_owed}")
def value(greeting):
    # Ensures the program is case-insensitive 
    greeting = greeting.lower()
    # Checks if the user's input starts with "hello"
    if greeting.startswith("hello"):
        return 0
    # Checks if the user's input starts with "h"
    elif greeting.startswith("h"):
        return 20
    # Checks if the user's input is otherwise
    else:
        return 100
# Calling the main function
if __name__ == "__main__":
    main()


