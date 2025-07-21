import random # You must use 'random' module for the computer to randomly pick between the 'choices' or the computer cannot play

choices = ['rock', 'paper', 'scissors']

player = input("Enter rock, paper, or scissors: ").lower() # Using input() lets the user type their move # Using .lower makes the input lowercase so that ROCK, Rock, and rock will all work
computer = random.choice(choices) # Using random.choice will generate a random item from the list in the script (in this case it is (choices))

if player not in choices:
    print("Invalid choice. Please choose rock, paper, or scissors.")
else:
    print(f"You chose {player}, computer chose {computer}.")

if player == computer:
    print("It's a tie.")
elif (player == 'rock' and computer == 'scissors') or \
     (player == 'paper' and computer == 'rock') or \
     (player == 'scissors' and computer == 'paper'): # Since all three separate conditions shows that the player wins, you can use 'or' operator to combine all three conditions into one elif statement
    print("You win.") 
else:
    print("Computer wins.")