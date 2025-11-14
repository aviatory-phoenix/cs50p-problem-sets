# Importing the emoji module
import emoji
# Prompts the user for input
input_str = input("Enter string: ")
# Converts the input string or substring(s) into (an) emoji(s) where applicable
# The use of language = "alias" enables both the full list and aliases
emojized_str = emoji.emojize(input_str, language = "alias")
# Outputs the converted string
output = print(f"Output: {emojized_str}")
