# Definition of the main function that prompts the user for input, converts it and prints the results
def main():
    input_str = input("Enter a string: ")
    input_str = convert(input_str)
    print(input_str)
# Definition of the function that converts the emoticons to emojis
def convert(text):
    text = text.replace(':)', '🙂')
    text = text.replace(':(', '🙁')
    return text
# Calling the main function
main()

