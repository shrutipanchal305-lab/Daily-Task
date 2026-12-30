print("===== SIMPLE CALCULATOR =====")

# Take input from user
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

# Take operator from user
operator = input("Enter operator (+, -, *, /, //, %): ")

# Perform calculation
if operator == "+":
    result = num1 + num2
    print("Addition =", result)

elif operator == "-":
    result = num1 - num2
    print("Subtraction =", result)

elif operator == "*":
    result = num1 * num2
    print("Multiplication =", result)

elif operator == "/":
    if num2 != 0:
        result = num1 / num2
        print("Division =", result)
    else:
        print("Error! Division by zero is not allowed.")

elif operator == "//":
    if num2 != 0:
        result = num1 // num2
        print("Floor Division =", result)
    else:
        print("Error! Division by zero is not allowed.")

elif operator == "%":
    if num2 != 0:
        result = num1 % num2
        print("Modulus =", result)
    else:
        print("Error! Division by zero is not allowed.")

else:
    print("Invalid operator!")
