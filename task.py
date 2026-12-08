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
option = [rock,paper,scissors]
user_choice = int(input("What do you choose? Tpe 0 for Rock ,1 for Paper or 2 for Scissor. "))
if user_choice < 0 or user_choice > 2:
    print("Invalid input! You lose.")
else :
    print(f"you chose :{option[user_choice]}")
    computer_choice = random.choice(option)
    print(f"Computer choose:{computer_choice}")

    if option[user_choice] == computer_choice :
        print("draw")
    else :

        if option[user_choice] == option[0] :
            if computer_choice == option[2] :
                print("you win")
            else :
                print("you loose")

        elif option[user_choice] == option[1] :
            if computer_choice == option[0] :
                print("you win")
            else :
                print("you loose")

        else :
            if computer_choice == option[1]  :
                print("you win")
            else :
                print("you loose")


