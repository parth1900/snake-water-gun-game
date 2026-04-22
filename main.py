'''
1 for snake 
-1 for water 
0 for gun 
'''

import random 

computer = random.choice([-1 , 1 , 0])
youstr = input("Enter your choice:")
youDict = {"snake" : 1 , "water" : -1 , "gun" : 0} 
reverseDict = {1 : "snake" , -1 : "water" , 0 : "gun"}


you = youDict[youstr] 

print(f"You choose {reverseDict[you]}/ncomputer choose {reverseDict[computer]}")


if computer == you :
    print("Its a draw")

else: 
    if(computer == -1 and you == 1 ) : 
        print("You win !")

    elif(computer == -1 and you == 0 ) : 
        print("You loose !")

    elif(computer == 1 and you == -1 ) : 
        print("You loose !")
        
    elif(computer == 1 and you == 0 ) : 
        print("You win !")

    elif(computer == 0 and you == -1 ) : 
        print("You win !")

    elif(computer == 0 and you == 1 ) : 
        print("You loose !")
                
    else:
        print("Something went wrong")
