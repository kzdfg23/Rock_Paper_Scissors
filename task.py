import random
rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''
player_input = input("What do you choose? Type 0 for Rock, 1 for Paper or 2 for Scissors \n")

cpu_input = random.choice([rock, paper, scissors])

if player_input == "0": # Rock
    print(rock)
    print(f"Computer chose:\n {cpu_input}")
    if cpu_input == rock:
        print("It's a draw")
    elif cpu_input == paper:
        print("You lose")
    else:
        print("You win!")
elif player_input == "1": # Paper
    print(rock)
    print(f"Computer chose:\n {cpu_input}")
    if cpu_input == rock:
        print("It's a draw")
    elif cpu_input == paper:
        print("You lose")
    else:
        print("You win!")
elif player_input == "2": # Scissors
    print(scissors)
    print(f"Computer chose:\n {cpu_input}")
    if cpu_input == rock:
        print("You lose")
    elif cpu_input == paper:
        print("You win!")
    else:
        print("It's a draw")
else:
    print("Incorrect input")