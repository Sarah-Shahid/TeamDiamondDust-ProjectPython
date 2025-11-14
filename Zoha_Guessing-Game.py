import random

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