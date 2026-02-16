op = input("Enter the operation: + - * /\n")
n1 = float(input("Enter the number 1\n"))
n2 = float(input("Enter the number 2\n"))

if op == "+":
    print(n1 + n2)
elif op == "-":
    print(n1 - n2)
elif op == "*":
    print(n1 * n2)
elif op == "/":
    if n2 != 0:
        print(n1 / n2)
    else:
        print("Error: Division by zero is not allowed")
else:
    print("Invalid operator")