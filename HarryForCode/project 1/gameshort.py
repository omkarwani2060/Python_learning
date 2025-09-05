'''
snake = 1
water = -1
gun = 0'''

import random
Computer = random.choice([1,-1,0])
youstr = input("Enter Your Answer: ")
youdict = {"s":1, "w":-1, "g":0}
reversedict= {1:"snake",-1:"water", 0:"gun"}

you = youdict[youstr]

print(f"you choice: {reversedict[you]} \nComputer choice: {reversedict[Computer]} ")

if (Computer == you):
    print("It's draw")
# elif(Computer== 1 and you==-1):  # 2
#     print("you lose!..")
# elif(Computer== 1 and you==0):     # -1
#     print("you Win!..")
# elif(Computer== -1 and you==1):     # -2
#     print("you Win!..")
# elif(Computer== -1 and you==0):  #1
#     print("you lose!..")
# elif(Computer== 0 and you==-1): #-1
#     print("you Win!..")
# elif(Computer== 0 and you==1):  # 1
#     print("you lose!..")
# else:
#     ("something went wrong!..")
else:
    if ((Computer - you) == -1 or (Computer - you) == 2):
        print("you lose")
    else:                                   # logic on game 
        print("you win")