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

sarah_calculator()import random

print("Welcome to the Number Guessing Game")
print("------------------------------------")

def play_game_zoha():
    num = random.randint(1,50)
    tries = 1 
    for i in range(50):
        guess = int(input("Your Guess : "))
        if guess == num:
            print("Congratulations! Your guess is correct.")
            print("Total Tries :", tries)
            play_again = int(input("Enter 1 if you want to play again. Enter 0 if you want to exit : "))
            if play_again == 1:
                num = random.randint(1,50)
                tries = 1
                continue
            else:
                print("Thanks for playing!")
                break
        elif guess > num:
            print("Too High! Please enter a lower number.")
            tries +=1
        else:
            print("Too Low! Please enter a higher number.")
            tries +=1
        print("------------------------------------")

play_game_zoha()