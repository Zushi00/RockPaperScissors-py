import random

choices = ['rock', 'paper', 'scissors']

comp_pick = random.choice (choices)

user_pick = input(("Rock, paper, or scissors? "))
user_pick = user_pick.lower()

if user_pick == "rock" and comp_pick == "paper":
    result = (f"You lose. {comp_pick.capitalize()} beats {user_pick}.")
elif user_pick == "rock" and comp_pick == "scissors":
    result = (f"You win! {user_pick.capitalize()} beats {comp_pick}!")
elif user_pick == "paper" and comp_pick == "rock":
    result = (f"You win! {user_pick.capitalize()} beats {comp_pick}!")
elif user_pick == "paper" and comp_pick == "scissors":
   result = (f"You lose. {comp_pick.capitalize()} beats {user_pick}.")
elif user_pick == "scissors" and comp_pick == "rock":
    result = (f"You lose. {comp_pick.capitalize()} beats {user_pick}.")
elif user_pick == "scissors" and comp_pick == "paper":
    result = (f"You win! {user_pick.capitalize()} beats {comp_pick}!")
elif user_pick == comp_pick:
    result = (f"Tie! You both picked {user_pick}.")
elif user_pick not in choices:
    result = ("Please enter a valid choice. ")

print (result)