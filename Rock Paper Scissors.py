import random
choices = ['Rock','Paper','Scissors']
while True:
    computer_choice = random.choice(choices)
    players_choice = input("Choose Rock or Paper or scissors")
    if players_choice == 'Rock' and computer_choice == 'Rock':
        print("Draw Match!")
    elif players_choice == 'Rock' and computer_choice == 'Paper':
        print("You Lost!")
    elif players_choice == 'Rock' and computer_choice == 'Scissors':
        print("You Won!")   
    elif players_choice == 'Paper' and computer_choice == 'Paper':
        print("Draw Match!")
    elif players_choice == 'Paper' and computer_choice == 'Rock':
        print("You Won!")
    elif players_choice == 'Paper' and computer_choice == 'Scissors':
        print("You Lost!")
    elif players_choice == 'Scissors' and computer_choice == 'Scissors':
        print("Draw Match!")
    elif players_choice == 'Scissors' and computer_choice == 'Paper':
        print("You Won!")
    elif players_choice == 'Scissors' and computer_choice == 'Rock':
        print("You Lost!")
    


  
