import random

computer=random.choice([-1,0,1])

user_input=input("Enter your choice : ")
lower_input=user_input.lower()
userDict = {"rock" : -1,"paper" : 0 , "scissor" : 1}
you = userDict[lower_input]


reverseDict = {-1 : "rock" , 0 : "paper" , 1 : "scissor"}

print(f"You choose {reverseDict[you]} and Computer choose {reverseDict[computer]}")

if(computer == you):
    print("It's a draw")
else:
    if(computer == -1 and you == 0):
        print("You Win!")
    elif(computer == -1 and you == 1):
        print("You Lose!")
    elif(computer == 0 and you == -1):
        print("You Lose!")
    elif(computer == 0 and you == 1):
        print("You Win!")
    elif(computer == 1 and you == -1):
        print("You Win!")
    elif(computer == 1 and you == 0):
        print("You Lose!")
    else:
        print("Oops,Something went wrong !")