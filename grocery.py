# Definition of a dictionary to store item name and count
items = {}
# Definition of the main function to populate,
# sort and print the dictionary's contents
def main(): 
    add_items()
    print()
    # Sorts the keys by alphabetical order and stores them in a list
    ordered_items = sorted(items)
    # Prints each key stored in the list with its
    # corresponding value from the dictionary
    for item in ordered_items:
        print(items[item], item)
# Definition of a function to input and store items with their count
def add_items():
    while True:
        try:
            new_item = input("")
            # Ensures the program is case-insensitive and
            # that any strings are uppercased before output
            new_item = new_item.upper()
            # If the item has previously been added to the dictionary
            if new_item in items:
                items[new_item] += 1
            # If the item is new
            else:
                items[new_item] = 1
        # Allows the user to escape the loop using Ctrl D
        except EOFError:
            break
# Calling the main function
main()


