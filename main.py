from services import *

while True:
    user = input("Enter stone/paper/scissors or exit: ").lower()

    if user == "exit":
        break

    comp = get_computer_choice()
    print("Computer:", comp)
    print(decide_winner(user, comp))