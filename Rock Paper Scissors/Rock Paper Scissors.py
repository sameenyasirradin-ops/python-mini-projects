import random

possibilities = ["rock", "paper", "scissors"]
computer_input = random.choice(possibilities)

my_move = input("Pls write your move").lower

if my_move == computer_input:
    print("Yes you guessed it right")
else:
    print("Try again")