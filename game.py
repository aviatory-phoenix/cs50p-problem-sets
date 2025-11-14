# Importing the random module
import random
# Definition of a function to input a positive integer which
# will be the upper bound of the random.randint(1, n) function
def input_level():
    while True:
        try:
            level = int(input("Level: "))
            if level <= 0:
                raise ValueError()
            return level
        # Loop continues unless a valid input is made
        except (TypeError, ValueError):
            continue
# Definition of the main function to input a positive integer as
# the user's guess, compare it to the random integer generated
# and output an appropriate message
def main():
    level = input_level()
    rand_num = random.randint(1, level)
    while True:
        try:
            guess_num = int(input("Guess: "))
            if guess_num <= 0:
                raise ValueError()
            if guess_num < rand_num:
                print("Too small!")
            elif guess_num > rand_num:
                print("Too large!")
            else:
                print("Just right!")
                # Loop breaks only after the number has been
                # guessed correctly
                break
        # Loop ensures a valid input is made
        except (TypeError, ValueError):
            continue
# Calling the main function
main()


