print("Simple calculator")
operator= input("enter the operator (+, -, *, /): ")
number1= float(input("enter the first number: "))
number2= float(input("enter the second number: ")) 
if operator == "+":
    result= number1 + number2
    print(f"{number1} + {number2} = {result}")
elif operator == "-":
    result= number1 - number2
    print(f"{number1} - {number2} = {result}")
elif operator == "*":
    result= number1 * number2
    print(f"{number1} * {number2} = {result}")
elif operator == "/":
    if number2 != 0:
        result= number1 / number2
        print(f"{number1} / {number2} = {result}")
    else:
        print("Operator not valid.")
