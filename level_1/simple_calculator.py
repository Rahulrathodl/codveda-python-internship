num1 = float(input("enter the first number: "))
num2 = float(input("enter the second number: "))
operation = input("enter the operation (+, -, *, /): ")
if operation == "+":
    print(num1 + num2)
elif operation == "-":
    print(num1 - num2)
elif operation == "*":
    print(num1 * num2)
elif operation == "/":
    if num2 != 0:
        print("error: cannot divide by zero.")
    else:
        print("result:", num1/num2)
else:
    print("Invalid operation")
                


