

print("===== PYTHON CALCULATOR =====")

while True:
    choice = input("\nDo you want to calculate or exit? (calculate/exit): ")

    if choice.lower() == "exit":
        print("Thank you for using the calculator!")
        break

    num1 = float(input("Enter first number: "))
    operator = input("Enter an operator (+, -, *, /): ")
    num2 = float(input("Enter second number: "))

    if operator == "+":
        result = num1 + num2

    elif operator == "-":
        result = num1 - num2

    elif operator == "*":
        result = num1 * num2

    elif operator == "/":
        if num2 != 0:
            result = num1 / num2
        else:
            result = None
            print("Error: Cannot divide by zero!")

    else:
        result = None
        print("Invalid operator!")

    if result is not None:
        print("Result:", result)
