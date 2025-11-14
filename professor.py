# Importing the random module
import random
# Definition of the main function
def main():
    # Gets the desired level from the user
    level = get_level()
    # Initializes the number of correct answers so far to 0
    correct_answers = 0
    # Initializes two empty lists to store the random integers that will be
    # used during the program
    x = []
    y = []
    # Program generates 10 problems
    for q_num in range(10):
        while True:
            try:
                while True:
                    repeat = False
                    # Integers generated are appended to the ends of lists x and y
                    x.append(generate_integer(level))
                    y.append(generate_integer(level))
                    # Ensures that each problem is distinct
                    if q_num > 0:
                        # Checks if the current pair of integer values has occurred before
                        for prev_q in range(q_num):
                            if (x[prev_q] == x[q_num] and y[prev_q] == y[q_num]) or (x[prev_q] == y[q_num] and y[prev_q] == x[q_num]):
                                repeat = True
                                break
                        # Loop repeated i.e. pair of integer values regenerated if it is not distinct
                        if prev_q == q_num - 1 and not repeat:
                            break
                    # Issue inapplicable to the first iteration of q_num
                    break
                # Calculates the correct answer
                correct_answer = x[q_num] + y[q_num]
                # Gets the user's answer and comapres it to the correct answer
                user_answer = int(input(f"{x[q_num]} + {y[q_num]} = "))
                if user_answer == x[q_num] + y[q_num]:
                    # correct_answers incremented by 1 if the user is correct
                    correct_answers += 1
                    break
                else:
                    raise ValueError()
            # If the user's answer is anything other than the correct answer
            except ValueError:
                failed_attempt = 1
                # User given a max of three attempts at one problem
                while failed_attempt < 3:
                    try:
                        # Prints an error message
                        print("EEE")
                        user_answer = int(input(f"{x[q_num]} + {y[q_num]} = "))
                        # Exits loop and increments correct_answers by 1 if the user
                        # reaches the correct answer on the second or third attempt
                        if user_answer == correct_answer:
                            correct_answers += 1
                            break
                        else:
                            failed_attempt += 1
                    # If the user's answer is anything other than the correct answer
                    except ValueError:
                        failed_attempt += 1
                # Prints the correct answer if the user is not able to reach it by the third attempt
                if failed_attempt == 3:
                    print("EEE")
                    print(f"{x[q_num]} + {y[q_num]} = {correct_answer}")
                break
    # Prints the total number of correct answers (out of 10) at the end of the program
    print(f"Score: {correct_answers}")
# Definition of a function to input and return the desired level
def get_level():
    # Loop continues unless an integer value of 1, 2 or 3 is input
    while True:
        try:
            level = int(input("Level: "))
            if level == 1 or level == 2 or level == 3:
                return level
        except:
            continue
# Definition of a function to generate a random integer based on the
# level selected i.e. n digits for level n
def generate_integer(level):
    match level:
        case 1:
            return random.randint(0, 9)
        case 2:
            return random.randint(10, 99)
        case 3:
            return random.randint(100, 999)
        # Function supports only values for level of 1, 2 and 3
        case _:
            raise ValueError()
# Calling the main function if there are no command-line arguments
if __name__ == "__main__":
    main()
