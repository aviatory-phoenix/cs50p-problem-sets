# Prompts the user for input
answer = input("What is the answer to the Great Question of Life, the Universe and Everything? ")
# Ensures the program is case- and space-insensitive
answer = answer.lower().strip()
# Checks if the user's answer matches the list of acceptable answers and
# outputs an appropriate result
match answer:
    case "42" | "forty-two" | "forty two":
        print("Yes")
    case _:
        print("No")
