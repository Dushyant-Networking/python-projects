print ("ATM MACHINE")
z = 0
print ("Welcome to SBI ATM")
y = ("MENU","1:CHECK BALANCE","2:DEPOSIT","3:WITHDRAW","4:exit")
while z < len(y):
    print(y[z])
    z+=1
order = (int(input("what would you like to do :")))
if order==3:
    print("please enter your ammount :")
    w=(int(input("HERE:")))
    if w<=10000:
      print ("AMOUNT SUCESSFULLY WITHDRAWN")
      print ("PLEASE COLLECT YOUR CASH")
    if  w >10000:
      print ("INSUFFICIENT BALANCE")
elif order==1:
    print ("your balance is Rs 10000")
    print (y[0])
    print (y[1])
    print (y[2])
    print (y[3])
    print (y[4])
elif order==2:
    print ("please visit the Deposit machine")
    print (y[0])
    print (y[1])
    print (y[2])
    print (y[3])
    print (y[4])
elif order==4:
    print ("THANKYOU FOR VISITING SBI")
    print (y[0])
    print (y[1])
    print (y[2])
    print (y[3])
    print (y[4])
else:
    print ("WRONG OPTION ")
    print (y[0])
    print (y[1])
    print (y[2])
    print (y[3])
    print (y[4])
while z < len(y):
    print(y[z])
    z+=1
    