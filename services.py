import random

choices = ["stone", "paper", "scissors"]

def get_computer_choice():
    return random.choice(choices)

def decide_winner(user, comp):
    if user == comp:
        return "Draw"
    elif (user == "stone" and comp == "scissors") or \
         (user == "paper" and comp == "stone") or \
         (user == "scissors" and comp == "paper"):
        return "You Win"
    else:
        return "Computer Wins"