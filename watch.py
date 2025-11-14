# Importing the necessary module
import re
# Definition of the main function to call parse() on the input
def main():
    print(parse(input("HTML: ")))
# Definition of a function to convert the input URL (if it matches a predefined foramt) into a specific shorter format
def parse(s):
    if match:= re.search("^<iframe.*?src=\"https?://(www\.)?youtube\.com/embed/(?P<video_id>xvFZjo5PgG0)\".*?</iframe>$", s):
        return(f"https://youtu.be/{match.group("video_id")}")
# Calling the main function 
if __name__ == "__main__":
    main()
