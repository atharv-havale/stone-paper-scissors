from random import choice


while True:
    print("\n[0 = stone , 1 = paper , 2 = scissor ]")
    user = int(input("Enter your choice [0,1,2]:  "))

    Dir = {0: "stone", 1: "paper", 2: "scissor"}

    ai = choice([0,1,2])
    print(ai)

    print(f"Your choice = {Dir[user]} \nAi choice = {Dir[ai]}")

    #smart and short
    if (user==ai):
        print("MATCH DRAW!")
    else:
        if ((user==0 and ai==1) or (user==1 and ai==2) or (user==2 and ai==0)):
            print("AI WIN !")
        elif ((user==0 and ai==2) or (user==1 and ai==0) or (user==2 and ai==1)):
            print("YOU WIN !")
        else:
            print("SOMETHING IS WRONG!")

    again = int(input("\nTo play again Enter = 1: "))
    if again != 1:
        print("~~~ GAME OVER! ~~~")
        break


#LOGICAL AND UNDERSTANDABLE

# if (user==0 and comp==0):
#     print("MATCH DRAW!")
# elif(user==0 and comp==1):
#     print("AI WIN !")
# elif(user==0 and comp==2):
#     print("YOU WIN !")
# elif(user==1 and comp==0):
#     print("YOU WIN !")
# elif(user==1 and comp==1):
#     print("MATCH DRAW!")
# elif(user==1 and comp==2):
#     print("AI WIN !")
# elif(user==2 and comp==0):
#     print("AI WIN !")
# elif(user==2 and comp==1):
#     print("YOU WIN !")
# elif(user==2 and comp==2):
#     print("MATCH DRAW!")
# else:
#     print("SOMETHING IS WRONG!")