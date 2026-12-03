num1 = float(input("Enter first number: "))
op1 = input("Enter first operator (+, -, *, /): ")
num2 = float(input("Enter second number: "))
op2 = input("Enter second operator (+, -, *, /): ")
num3 = float(input("Enter third number: "))
if op2 == "*" or op2 == "/":
    # Solve the second part first
    if op2 == "*":
        temp = num2 * num3
    else:
        temp = num2 / num3
    if op1 == "+":
        result = num1 + temp
    elif op1 == "-":
        result = num1 - temp
    elif op1 == "*":
        result = num1 * temp
    elif op1 == "/":
        result = num1 / temp

else:
    if op1 == "+":
        temp = num1 + num2
    elif op1 == "-":
        temp = num1 - num2
    elif op1 == "*":
        temp = num1 * num2
    elif op1 == "/":
        temp = num1 / num2

    if op2 == "+":
        result = temp + num3
    elif op2 == "-":
        result = temp - num3

print("Final Answer:", result)
