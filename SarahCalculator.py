def sarah_calculator ():
    #take input for two numbers.
    num1 = int (input("Enter the first number."))
    num2 = int (input("Enter the second number."))

    operation = int (input ("Choose the operation you want to perform.\n1. Addition\n2. Subtraction\n3. Multiplication\n4. Division\nPress 0 to exit.\n"))
    while operation != 0:
        if operation == 1:
            print (f"{num1} + {num2} = {num1 + num2}\n")
        elif operation == 2:
            print (f"{num1} - {num2} = {num1 - num2}\n")
        elif operation == 3:
            print (f"{num1} x {num2} = {num1 * num2}\n")
        elif operation == 4:
            if num2 == 0:
                print ("ERROR: Division by zero is not possible.\n")
            else:
                print (f"{num1} / {num2} = {num1/num2}\n")
        else:
            print ("ERROR: Please select from 0-4.\n")
        operation = int (input ("Choose the operation you want to perform next.\n1. Addition\n2. Subtraction\n3. Multiplication\n4. Division\nPress 0 to exit.\n"))

    print ("You have exited the program.\n")

sarah_calculator()