# Sets price as constant
price = 50
# Initializes the total amount entered to 0
amount_entered = 0
# Loop executes only while the total amount entered remains less than 50
while amount_entered < price:
    # Prompts the user for input
    coin = int(input("Please insert a coin: "))
    # Total amount entered incremented only if the coin is of a valid denomination
    if coin == 5 or coin == 10 or coin == 25:
        amount_entered += coin
    amount_due = price - amount_entered
    if amount_entered < price:
        print(f"Amount Due: {amount_due}")
# Prints the changed owed once the loop has terminated
# i.e. amount entered has equalled or exceeded 50
print(f"Change Owed: {amount_due * -1}")

