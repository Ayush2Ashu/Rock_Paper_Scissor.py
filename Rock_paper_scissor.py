# Rock , Paper , Scissor
import random
user_choice =input("Enter your choice (Rock , Paper , Scissor) : ")
my_list = ['Rock','Paper','Scissor']
computer_choice = random.choice(my_list) 
print("Computer choose ", computer_choice , "\nUser Choose ", user_choice)

if user_choice == computer_choice:
    print("Its tie. ")
elif user_choice == "Rock" :
    if computer_choice == "Paper":
        print("Paper stops Rock Computer win...")
    elif computer_choice == "Scissor":
        print("Rocks break Scissor User win...")

elif user_choice == "Paper" :
    if computer_choice == "Rock":
        print("Paper stops Rock User win...")
    elif computer_choice == "Scissor":
        print("Paper cuted by Scissor Computer Win...")

elif user_choice == "Scissor" :
    if computer_choice == "Paper":
        print("Paper cuted by Scissor User win...")
    elif computer_choice == "Rock":
        print("Rocks break Scissor Computer win...")
