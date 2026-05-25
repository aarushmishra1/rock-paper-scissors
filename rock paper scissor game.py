#rock paper scissors game


#importing random 
import random
numbers = (1, 2, 3)
random_number = random.choice(numbers)


#input
userinput = input("rock paper or scissors?: ")

#telling what the user chose
if userinput.lower() == "rock":
    print("you chose rock")
if userinput.lower() == "paper":
    print("you chose paper")
if userinput.lower() == "scissors":
    print("you chose scissors")
if userinput.lower() != "rock" and userinput.lower() != "paper" and userinput.lower() != "scissors":
    print("Invalid input! Run the program again.")

#computer output and game logic
if userinput.lower() == "rock" and random_number == 1:
    print("computer chose rock")
    print("draw!")
if userinput.lower() == "rock" and random_number == 2:
    print("computer chose paper")
    print("computer wins!")
if userinput.lower() == "rock" and random_number == 3:
    print("computer chose scissors")
    print("you win!")

if userinput.lower() == "paper" and random_number == 1:
    print("computer chose rock")
    print("you win!")
if userinput.lower() == "paper" and random_number == 2:
    print("computer chose paper")
    print("draw!")
if userinput.lower() == "paper" and random_number == 3:
    print("computer chose scissors")
    print("computer wins!")

if userinput.lower() == "scissors" and random_number == 1:
    print("computer chose rock")
    print("computer wins!")
if userinput.lower() == "scissors" and random_number == 2:
    print("computer chose paper")
    print("you win!")
if userinput.lower() == "scissors" and random_number == 3:
    print("computer chose scissors")
    print("draw!")
