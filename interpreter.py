# Prompts the user for input
expression = input("Please enter your expression: ")
# Splits the input expression into values and operator
x, y, z = expression.split()
# Converts the numerical values into integers
x = int(x)
z = int(z)
# Checks the entered operator and performs the appropriate calculation
match y:
    case "+":
        result = x + z
    case "-":
        result = x - z
    case "*":
        result = x * z
    case "/":
        result = x / z
# Prints the result of the calculation as a floating value, correct to 1 decimal place
print(f"{result:.1f}")
