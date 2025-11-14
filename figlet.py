# Importing all necessary modules
import sys
import random
from pyfiglet import Figlet
# Figlet functions need to be called on an instance
# of Figlet rather than the Figlet class itself
figlet = Figlet()
# If there are no command-line arguments:
if len(sys.argv) == 1:
    # A random font is selected and set
    rand_font = random.choice(figlet.getFonts())
    figlet.setFont(font=rand_font)
    # String input by the user is rendered in the randomly chosen font
    input_str = input("Enter a string: ")
    print(figlet.renderText(input_str))
# If there are two command-line arguments:
elif len(sys.argv) == 3:
    # Exits if the first command-line argument is not "-f" or "--font"
    if (sys.argv[1] == "-f" or sys.argv[1] == "--font"):
        # Exits if the second command-line argument is not
        # in the list of fonts supported by Figlet
        if (sys.argv[2] in figlet.getFonts()):
            # Second command-line argument set as font
            figlet.setFont(font=sys.argv[2])
            # String input by the user is rendered in the chosen font
            input_str = input("Enter a string: ")
            print(figlet.renderText(input_str))
        else:
            sys.exit("Invalid usage" )
    else:
        sys.exit("Invalid usage")
# Exits if there is one or more than two command-line arguments
else:
    sys.exit("Invalid usage")


