# Prompts the user for input
filename = input("Enter file name: ")
# Ensures the program is case- and space-insensitive
filename = filename.lower().strip()
# Checks the file extension and outputs the appropriate media type
if filename.endswith(".gif"):
    print("image/gif")
elif filename.endswith((".jpg",".jpeg")):
    print("image/jpeg")
elif filename.endswith(".png"):
    print("image/png")
elif filename.endswith(".pdf"):
    print("application/pdf")
elif filename.endswith(".txt"):
    print("text/plain")
elif filename.endswith(".zip"):
    print("application/zip")
else:
    print("application/octet-stream")




