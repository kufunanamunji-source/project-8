
num1 = float(input("6: "))
operator = input("(+, -, /, %, *): ")
num2 = float(input("3: "))

if operator == "+": print(num1 + num2)
elif operator == "-": print(num1 - num2)
elif operator == "*": print(num1 * num2)
elif operator == "/": print(num1 / num2 if num2 != 0 else "Error: Division by zero")
elif operator == "%": print(num1 % num2 if num2 != 0 else "Error: Division by zero")
elif operator == "**": print(num1 ** num2)
else: print("Invalid operator")
