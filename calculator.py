import os
clear = lambda: os.system('cls')

def add(num1,num2):
    return num1 + num2
def subtract(num1,num2):
    return num1 - num2
def multiply(num1,num2):
    return num1 * num2
def divide(num1,num2):
    return num1 / num2

calc_dict = {"+":add, "-":subtract, "*":multiply, "/":divide}

def calculator():
    n1 = float(input("Enter first number: "))

    calculating=True
    while calculating:
        op_list = []
        for key in calc_dict:
            op_list.append(key)
        print(op_list)
        op = input("Choose an operation from the list above: ")
        n2 = float(input("Enter second number: "))

        if op in op_list:
            result=calc_dict[op](n1,n2)
            print(f"{n1} {op} {n2} = {result}")
        else:
            print("Invalid operation. Please choose from the list above.")
            op = input("Choose an operation from the list above: ")
        choice = input(f"Do you want to continue calculating with {result} or start a new calculation? (y/n): ")
        if choice == "y":
            n1=result
        else:
            calculating=False
            clear()
            calculator()
    
calculator()