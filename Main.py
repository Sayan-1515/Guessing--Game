import random 
numbers = random.randint(1,10)


while True:
    user_choice = input("Guess a number between 1 to 10 or press Q to quit: ")
    if(user_choice == "Q" or user_choice == "q"):
        print("You chose to quit the game.")
        break
    user_choice = int(user_choice)
    
    if(user_choice == numbers):
        print("congrasulations you guessed it right")
        break
    elif (user_choice<numbers):
        print("Try again! your guess is too low")
    else:
        print("Try again! your guess is too high")
        
print("Game Over")