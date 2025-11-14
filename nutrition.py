# Defining a dictionary with fruit names and corresponding calories
calories = {"apple": "130",
            "avocado": "50",
            "banana": "110",
            "cantaloupe": "50",
            "grapefruit": "60",
            "grapes": "90",
            "honeydew melon": "50",
            "kiwifruit": "90",
            "lemon": "15",
            "lime": "20",
            "nectarine": "60",
            "orange": "80",
            "peach": "60",
            "pear": "100",
            "pineapple": "50",
            "plums": "70",
            "strawberries": "50",
            "sweet cherries": "100",
            "tangerine": "50",
            "watermelon": "80"}
# Prompts the user for input
fruit_name = input("Please enter fruit: ")
# Ensures the program is case-insensitive
fruit_name = fruit_name.lower()
# Checks if the input item is a key in the dictionary and prints the value for calories
if fruit_name in calories:
    print(f"Calories: {calories[fruit_name]}")
