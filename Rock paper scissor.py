import random
print ("ROCK PAPER SCISSOR")
print ("GAME START")
print ("TOTAL OF 10 ROUNDS ")
dd = ["rock","paper","scissor"]
Myscore=0
Yourscore=0
NAME=input("PLEASE ENTER YOUR NAME :")
n=0
while n<=6:
    you = (input("Please provide your choice (rock/paper/scissor) :" ))
    me = random.choice(dd)
    print (me)
    if you=="rock" and me=="paper":
        print ("I WIN ")
        Myscore+=1
    elif you==me:
        print("MATCH DRAW")
    elif you=="rock" and me=="scissor":
        print ("YOU WIN")
        Yourscore+=1
    elif you=="paper" and me=="rock":
        print("YOU WIN")
        Yourscore+=1
    elif you=="paper" and me=="scissor":
        print("I WIN")
        Myscore+=1
    elif you=="scissor" and me=="rock":
        print("I WIN")
        Myscore+=1
    elif you=="scissor" and me=="paper":
        print("YOU WIN")
        Yourscore+=1
    else:
        print ("WRONG ENTRY\nPLEASE PROVIDE A VALID OPTION (rock/paper/scissor)")
    n+=1
print (Myscore)
print(Yourscore)
if Yourscore>Myscore:
    print ("CONGRATULATION",NAME,"YOU ARE REALLY LUCKY")
elif Myscore>Yourscore:
    print("YOU LOSE",NAME,"BETTER LUCK NEXT TIME")
else:
    print("IT'S A TIE\nTRY AGAIN")




    
    


