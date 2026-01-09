import random

comp_pick = random.randint (1, 3)
1="rock"
2="paper"
3="scissors"

user_pick = input(int("Rock (1), paper (2), or scissors (3)"))

if user_pick == comp_pick:
    print ("Tie! Pick again. ")
elif user_pick > comp_pick:
    print (f"You win! {user_pick} beats {comp_pick}")
elif comp_pick > user_pick:
    print (f"You lose. {comp_pick} beats {user_pick}")
elif ValueError:
    print ("Please enter a valid number. ")

