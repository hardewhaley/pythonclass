num1 = float(input("Enter your number "))
operator = str(input("Enter the operator (+, -, *, /): "))
num2 = float(input("Enter your number"))

if operator == "+":
    print(num1 + num2)
elif operator == "-":
    print(num1 - num2)
elif operator == "*":
    print(num1 * num2)
elif operator == "/":
    if num2 == 0:
        print("Error: number cant work, please enter a new number")
    else:
        print(num1 / num2)
else:
    print("Invalid operator")