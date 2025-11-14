# Importing the necessary module
import re


# Definition of the main function to call validate() on the input
def main():
    print(validate(input("IPv4 Address: ")))


# Definition of a function to validate the ip address passed to it as argument
def validate(ip):
    # Ensures that the ip address is of the correct format
    if match := re.search(r"^(\d{1,3})\.(\d{1,3})\.(\d{1,3})\.(\d{1,3})$", ip):
        for group in match.groups():
            # Ensures each of the hex numbers therein are within the range 0 to 255 inclusive
            if 0 <= int(group) <= 255:
                # Ensures there are no leading zeros
                if 1 <= int(group) <= 255:
                    if not group.startswith("0"):
                        continue
                    # Returns the appropriate boolean values
                    else:
                        return False
            else:
                return False
        return True
    else:
        return False


# Calling the main function
if __name__ == "__main__":
    main()
