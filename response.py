# Importing the required module
import validators
# Prompts the user for input
input_email = input("What's your email address? ")
# validators.email() checks that the user's input matches the required format, and
# an appropriate message is output 
if validators.email(input_email):
    print("Valid")
else:
    print("Invalid")
