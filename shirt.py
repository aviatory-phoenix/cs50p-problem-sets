# Importing the necessary module(s)
import sys
import os
from PIL import Image, ImageOps
# Definition of a function to validate to user's input
def is_valid_input(user_input):
    # Ensures there are exactly two command-line arguments
    if len(user_input) < 2:
        print("Too few command-line arguments")
    elif len(user_input) > 2:
        print("Too many command-line arguments")
    else:
        # Passes the command-line arguments to appropriate variables
        input_file = user_input[0]
        output_file = user_input[1]
        # Splits and stores both file names as root and extension
        input_root, input_ext = os.path.splitext(input_file)
        output_root, output_ext = os.path.splitext(output_file)
        # Ensures that file names have an extension which is one of ".jpeg", ".jpg" or ".png"
        if input_ext.endswith((".jpeg", ".jpg", ".png")):
            if output_ext.endswith((".jpeg", ".jpg", ".png")):
                # Ensures both file names have the same extension
                if input_ext == output_ext:
                    return True
                # Prints appropriate error messages
                else:
                    print("Input and output have different extensions")
            else:
                print("Invalid output")
        else:
            print("Invalid input")
    return False
# Definition of the main function to overlay shirt onto the input image
def main():
    try:
        # Passes all command-line arguments to user_input
        user_input = sys.argv[1:]
        if is_valid_input(user_input):
            # Passes both command-line arguments to appropriate variables
            input_file = user_input[0]
            output_file = user_input[1]
            # Opens the input image specified in the first command-line argument into input_image
            input_image = Image.open(input_file)
            # Opens shirt.png into shirt
            shirt = Image.open("shirt.png")
            # Returns the size of shirt to size
            size = shirt.size
            # Adjusts the size of the input image so that it matches that of shirt
            input_image = ImageOps.fit(image = input_image, size = size, method = Image.BICUBIC, bleed = 0.0, centering = (0.5, 0.5))
            # Overlays shirt onto the input image
            input_image.paste(shirt, shirt)
            # Saves the final image with the name specified in the second command-line argument
            input_image.save(output_file)
        else:
            # Program exits if is_valid_input is unable to validate the user's input
            sys.exit(1)
    # Program exits if the input file cannot be found
    except FileNotFoundError:
        sys.exit("Input does not exist")
# Calling the main function
main()



