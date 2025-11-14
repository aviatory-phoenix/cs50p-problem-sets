# Definition of a dictionary with menu items and prices
menu =  {"Baja Taco": 4.25,
        "Burrito": 7.50,
        "Bowl": 8.50,
        "Nachos": 11.00,
        "Quesadilla": 8.50,
        "Super Burrito": 8.50,
        "Super Quesadilla": 9.50,
        "Taco": 3.00,
        "Tortilla Salad": 8.00}
# Initializes total cost to 0
total_cost = 0
while True:
    try:
        item = input("Item: ")
        # Ensures the program as case-insensitive
        # and any input meets the dictionary's format
        item = item.title()
        # Adds the cost of the item to the total cost
        total_cost += menu[item]
        # Prints the total cost to 2 decimal places
        print(f"Total: ${total_cost:.2f}")
    # Reprompts the user if an item not on the menu is input
    except KeyError:
        continue
    # Exits the loop if Ctrl D is entered 
    except EOFError:
        print( )
        break
