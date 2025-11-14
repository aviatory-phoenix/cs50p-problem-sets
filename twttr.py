# Definition of the main function that prompts the user for input,
# strips it of any vowels and prints the result
def main():
    input_str = input("Enter a string: ")
    print(vowel_strip(input_str))
# Definition of a function to strip a string passed to it as an argument of
# any vowels
def vowel_strip(str):
    vowels = ["a", "e", "i", "o", "u"]
    # Ensures the program is both case-insensitive and
    # does not change the case of the original string
    capital_vowels = [vowel.upper() for vowel in vowels]
    for n in str:
        if n in vowels or n in capital_vowels:
            str = str.replace(n, "")
    return str
# Calling the main function 
main()

