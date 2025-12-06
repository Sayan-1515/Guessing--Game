# Guessing Game
# This is a simple number guessing game where the user has to guess a number between 1 and 10.

# Importing the random module to generate a random number
import random 
numbers = random.randint(1,10)

### Starting the game loop
while True:
    user_choice = input("Guess a number between 1 to 10 or press Q to quit: ")
    if(user_choice == "Q" or user_choice == "q"):
        print("You chose to quit the game.")
        break
    user_choice = int(user_choice)
    
    if(user_choice == numbers):  # User guessed the correct number
        print("congrasulations you guessed it right")
        break
    
    elif (user_choice<numbers):# User's guess is too low
        print("Try again! your guess is too low")
        
    else:# User's guess is too high
        print("Try again! your guess is too high")
           
# If the user chooses to quit or guesses correctly, the game ends        
print("Game Over")